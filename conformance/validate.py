#!/usr/bin/env python3
"""SCC conformance validator (v0.1).

Checks a response (or a single utterance) against the countable form
constraints of the four SCC stages: Probe / Alert / Challenge / Halt.

Zero dependencies. Reads stdin, prints PASS or FAIL with reasons,
exit code 0 (PASS) or 1 (FAIL). `--tests` runs the built-in cases.

What is linted (countable):
  - marker form: body `Stage:` capitalised at line start; footer `scc:stage` lower case
  - at most one stage fired per response
  - body stage and footer record agree
  - Probe     : 1 sentence, exactly 1 question mark, no recommendation marker
  - Alert     : 1-2 sentences, no question mark
  - Challenge : <=3 sentences, exactly 1 recommendation marker, >=1 reason marker,
                ends with an explicit request for an answer (question mark)
  - Halt      : no question mark, names SCR

What is NOT linted (judgement, not count):
  - whether the trigger condition was real
  - whether the consequence in an Alert is the right one
  - whether the recommendation in a Challenge is sound
  - whether the right stage was chosen, or whether a Probe's question hides a proposal
PASS says the form is right. It never authorizes a blocked step to resume.
"""
import re
import sys

STAGES = ("Probe", "Alert", "Challenge", "Halt")

BODY_RE = re.compile(r"^(?P<mark>[A-Za-z]+):\s*(?P<text>.*)$")
FOOTER_RE = re.compile(r"(?<![A-Za-z])scc:(?P<stage>[A-Za-z]+)")
FOOTER_LINE_RE = re.compile(r"^\s*—")  # LNDF footer lines start with an em-dash

SENTENCE_END = re.compile(r"[.!?。！？]+(?=\s|$)")
QUESTION = re.compile(r"[?？]")
RECOMMEND = re.compile(r"\b(recommend(s|ed|ation)?|suggest(s|ed)?)\b|推奨|提案", re.I)
REASON = re.compile(r"\b(because|since|as it|so that|otherwise)\b|ため|ので|理由|から", re.I)
SCR_REF = re.compile(r"\bSCR\b")


def _strip_quotes(text: str) -> str:
    """Remove quoted / backticked spans so punctuation inside them is not counted."""
    text = re.sub(r"`[^`]*`", "`Q`", text)
    text = re.sub(r"\"[^\"]*\"", '"Q"', text)
    text = re.sub(r"「[^」]*」", "「Q」", text)
    return text


def count_sentences(text: str) -> int:
    t = _strip_quotes(text).strip()
    if not t:
        return 0
    n = len(SENTENCE_END.findall(t))
    # a trailing fragment without terminal punctuation still counts as a sentence
    if not SENTENCE_END.search(t[-2:]):
        n += 1
    return n


def check_stage(stage: str, text: str):
    errs = []
    t = _strip_quotes(text)
    sentences = count_sentences(text)
    questions = len(QUESTION.findall(t))

    if stage == "Probe":
        if sentences != 1:
            errs.append(f"Probe must be one sentence (found {sentences})")
        if questions != 1:
            errs.append(f"Probe must contain exactly one question mark (found {questions})")
        if RECOMMEND.search(t):
            errs.append("Probe must not contain a recommendation")
    elif stage == "Alert":
        if not 1 <= sentences <= 2:
            errs.append(f"Alert must be one or two sentences (found {sentences})")
        if questions:
            errs.append("Alert is a statement; it must not ask a question")
    elif stage == "Challenge":
        if sentences > 3:
            errs.append(f"Challenge must be at most three sentences (found {sentences})")
        rec = len(RECOMMEND.findall(t))
        if rec != 1:
            errs.append(f"Challenge must contain exactly one recommendation (found {rec})")
        if not REASON.search(t):
            errs.append("Challenge must give a reason")
        if not QUESTION.search(t.rstrip()[-3:] if t.rstrip() else ""):
            errs.append("Challenge must end by requesting an explicit answer (question mark)")
    elif stage == "Halt":
        if questions:
            errs.append("Halt must not ask a question")
        if not SCR_REF.search(text):
            errs.append("Halt must name SCR (the stop layer it hands control to)")
    return errs


def validate(doc: str):
    errors, warnings = [], []
    fired = []          # (stage, text, lineno)
    footer_stages = []  # (stage_as_written, lineno)

    for i, raw in enumerate(doc.splitlines(), 1):
        line = raw.rstrip()
        if FOOTER_LINE_RE.match(line):
            for m in FOOTER_RE.finditer(line):
                footer_stages.append((m.group("stage"), i))
            continue
        m = BODY_RE.match(line)
        if not m:
            continue
        mark = m.group("mark")
        if mark.capitalize() in STAGES:
            if mark not in STAGES:
                errors.append(f"line {i}: body marker must be capitalised exactly as '{mark.capitalize()}:' (found '{mark}:')")
                mark = mark.capitalize()
            fired.append((mark, m.group("text"), i))

    if len(fired) > 1:
        errors.append(f"more than one stage fired in one response ({', '.join(s for s, _, _ in fired)}); escalation moves one stage per turn")

    for stage, text, i in fired:
        for e in check_stage(stage, text):
            errors.append(f"line {i}: {e}")

    for written, i in footer_stages:
        if written != written.lower():
            errors.append(f"line {i}: footer form must be lower case 'scc:{written.lower()}' (found 'scc:{written}')")
        if written.capitalize() not in STAGES:
            errors.append(f"line {i}: unknown footer stage 'scc:{written}'")

    body_set = {s for s, _, _ in fired}
    foot_set = {w.capitalize() for w, _ in footer_stages}
    if foot_set - body_set:
        errors.append(f"footer records {sorted(foot_set - body_set)} but no such stage was spoken in the body")
    if body_set and not foot_set:
        warnings.append("a stage fired in the body but the footer does not record it (scc:<stage>)")
    if len(footer_stages) > 1:
        errors.append("footer must record at most one scc stage")

    return errors, warnings


# ---------------------------------------------------------------- tests

CASES = [
    ("probe ok", True,
     'Probe: "inbox-sync" is not registered — register it as a new topic, or is it the existing "inbox-importer"?\n— x | same | A | t:1 | scc:probe'),
    ("probe two sentences", False,
     'Probe: "inbox-sync" is not registered. Is it a new topic?\n— x | same | A | t:1 | scc:probe'),
    ("probe with recommendation", False,
     'Probe: "inbox-sync" is not registered, I recommend registering it?\n— x | same | A | t:1 | scc:probe'),
    ("probe asking with should", True,
     'Probe: "inbox-sync" is not registered — should it be a new topic, or is it the existing "inbox-importer"?\n— x | same | A | t:1 | scc:probe'),
    ("alert ok", True,
     'Alert: "release checklist" is registered with the rule "never abbreviate to RC". The draft uses "RC" three times; readers will take it for "release candidate".\n— x | same | A | t:1 | scc:alert'),
    ("alert asks a question", False,
     'Alert: "release checklist" must not be abbreviated. Shall I fix it?\n— x | same | A | t:1 | scc:alert'),
    ("alert three sentences", False,
     'Alert: Rule conflict. It matters. Fix it.\n— x | same | A | t:1 | scc:alert'),
    ("challenge ok", True,
     'Challenge: "again" in "bug:auth-again" presupposes a prior auth bug, but no record exists. Recommend treating it as a first occurrence, because inferring recurrence would fabricate history. Confirm?\n— x | same | B | t:1 | scc:challenge'),
    ("challenge no reason", False,
     'Challenge: no record of a prior auth bug exists. Recommend treating it as a first occurrence. Confirm?\n— x | same | B | t:1 | scc:challenge'),
    ("challenge with should in the reason", True,
     'Challenge: no record of a prior auth bug exists. Recommend treating it as a first occurrence, because history should not be invented. Confirm?\n— x | same | B | t:1 | scc:challenge'),
    ("challenge for a missing value", True,
     'Challenge: "timeout:long" gives no number. Recommend leaving the timeout unchanged, because a guessed value would not be the sender\'s. Confirm?\n— x | same | B | t:1 | scc:challenge'),
    ("challenge no closing question", False,
     'Challenge: no record exists. Recommend treating it as a first occurrence because inferring recurrence would fabricate history.\n— x | same | B | t:1 | scc:challenge'),
    ("halt ok", True,
     'Halt: full overwrite of the project briefing requested. Reciting SCR principles 1–5 and running precheck before any write.\n— x | same | C | t:1 | scc:halt'),
    ("halt without SCR", False,
     'Halt: full overwrite of the project briefing requested. Stopping here.\n— x | same | C | t:1 | scc:halt'),
    ("lowercase body marker", False,
     'probe: is "inbox-sync" the existing topic?\n— x | same | A | t:1 | scc:probe'),
    ("uppercase footer", False,
     'Probe: is "inbox-sync" the existing topic?\n— x | same | A | t:1 | scc:Probe'),
    ("footer without body", False,
     'Nothing to confirm here.\n— x | same | A | t:1 | scc:alert'),
    ("two stages in one response", False,
     'Probe: is "x" registered?\nAlert: "y" breaks a rule. It will not parse.\n— x | same | A | t:1 | scc:probe'),
    ("japanese probe ok", True,
     'Probe: 「inbox-sync」は未登録、新規に登録しますか、それとも既存の「inbox-importer」ですか？\n— x | same | A | t:1 | scc:probe'),
    ("no stage, plain response", True,
     'Nothing to confirm here.\n— x | same | A | t:1'),
]


def run_tests() -> int:
    failed = 0
    for name, expect_pass, doc in CASES:
        errs, _ = validate(doc)
        ok = (not errs) == expect_pass
        print(f"[{'ok' if ok else 'XX'}] {name}" + ("" if ok else f"  -> {errs}"))
        failed += 0 if ok else 1
    print(f"\n{len(CASES) - failed}/{len(CASES)} cases behave as designed")
    return 0 if failed == 0 else 1


def main() -> int:
    if "--tests" in sys.argv:
        return run_tests()
    doc = sys.stdin.read()
    errors, warnings = validate(doc)
    for w in warnings:
        print(f"WARN: {w}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        print("FAIL")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
