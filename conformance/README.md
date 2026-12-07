# SCC conformance suite (v0.1)

A deterministic validator for the four SCC stages. It checks **form**, which can be counted, and leaves **judgement** (was the trigger real, is the recommendation sound) to the reader.

```
python3 validate.py < response.txt     # PASS / FAIL + reasons, exit 0 / 1
python3 validate.py --tests            # run the built-in cases
```

Zero dependencies. Stdin in, verdict out, so it can sit in a hook, a CI step, or a pre-send check.

PASS means the form is right. It does not mean the right stage was chosen or that the receiver understood, and it never authorizes a blocked step to resume: that takes the answer of the party the stage was addressed to.

## Rules

| # | Rule | Stage | Why it is countable |
|---|---|---|---|
| R1 | Body marker is the stage name, capitalised, at line start, followed by a colon (`Probe:`) | all | exact string |
| R2 | Footer form is lower case (`scc:probe`) | all | exact string |
| R3 | At most one stage fires per response | all | escalation moves one stage per turn |
| R4 | A footer record must match a stage spoken in the body | all | set comparison |
| R5 | One sentence, exactly one question mark, no recommendation marker | Probe | sentence count, `?` count, word list |
| R6 | One or two sentences, no question mark | Alert | sentence count, `?` count |
| R7 | At most three sentences, exactly one recommendation marker, at least one reason marker, ends with a question mark | Challenge | counts and word lists |
| R8 | No question mark, names `SCR` | Halt | `?` count, exact string |

A body stage with no footer record is a **WARN**, not a FAIL: the record layer belongs to LNDF, and a response written outside an LNDF session has no footer.

## Word lists

Recommendation markers: `recommend`, `suggest`, 推奨, 提案. `should` and べき are not markers: both are ordinary in a Probe ("should it be a new topic?") and inside a reason.
Reason markers: `because`, `since`, `as it`, `so that`, `otherwise`, ため, ので, 理由, から.

Text inside backticks, double quotes or 「」 is masked before counting, so punctuation in quoted terms (`bug:auth-again`, "Confirm?") does not count as a sentence break.

## Known limits

- Sentence splitting is punctuation-based. Abbreviations with internal periods (`e.g.`) over-count; write them out.
- The reason and recommendation markers are word lists, not parsers. A Challenge that gives a reason without any listed connector will fail R7; add the connector. A Challenge that recommends without a listed marker ("you should…") fails R7 the same way, and a Probe that recommends without one passes R5. A Probe whose question proposes an action ("…is not registered — shall I deploy to 5% of hosts?") also passes R5; the specification excludes it, the word lists cannot.
- Nothing here checks whether the shared-lexicon lookup that triggered the stage was correct. That is the lexicon's conformance, not SCC's.
- A bot's run report (see *Unattended Operation* in the specification) lists several stages and fails R3. A report mode is planned; until then, validate report lines one at a time.

## Relationship to the specification

Each rule cites the form constraint in the [SCC README](../README.md) it enforces. If a rule and the README disagree, the README wins and the rule is a bug.
