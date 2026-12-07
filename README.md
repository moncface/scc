# Shared Context Confirmation (SCC)

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

**The explicit, graded confirmation of interpretation, presupposition and limits between communicating agents — before either acts on them.**

---

## What Is SCC?

When two parties share prior context, their interpretations still diverge. Stopping ([SCR](https://github.com/moncface/scr)) and recording ([LNDF](https://github.com/moncface/lndf)) do not close that divergence by themselves. A stop tells the receiver *that* it must ask; a record tells both parties *what* was decided. Neither says *how* to ask, *how hard* to ask, or *when* asking is enough.

SCC is that missing layer. It defines four graded stages of confirmation, the conditions that trigger each stage, and the form each stage takes — so that a confirmation is neither skipped nor inflated.

- An agent that meets a term it has never seen registered asks a one-line question, not a paragraph.
- An agent that sees a registered term used against a registered rule states the conflict and its consequence.
- An agent whose lookup of a presupposition fails recommends one course and gives one reason.
- An agent facing an irreversible action stops, and hands control to SCR.

SCC is not a politeness protocol. It is a decision procedure for the level of assertiveness a confirmation should carry, derived from safety engineering.

---

## Four Stages of Graded Confirmation

The four stages are adopted from **PACE** — Probe, Alert, Challenge, Emergency — the graded-assertiveness protocol of aviation Crew Resource Management, later carried into medicine (where the final stage is often renamed *Escalate*). SCC renames the final stage **Halt**, because in this framework the final stage is a hand-off to the stop layer, SCR.

Each stage has a fixed form. The form constraints are countable on purpose: a confirmation that can be counted can be linted.

### 1. Probe

One question, one sentence. No recommendation.

The question asks what the term refers to. It does not propose an action: `"canary" is not registered — shall I deploy to 5% of hosts?` is a recommendation in the form of a question, not a Probe.

*Trigger:* a term, name or reference is not registered in the shared lexicon (see below).

*Example:* `Probe: "inbox-sync" is not registered — register it as a new topic, or is it the existing "inbox-importer"?`

### 2. Alert

The concern and its consequence. At most two sentences.

*Trigger:* a registered term is used in a way that conflicts with a registered rule, or a form registered as forbidden appears.

*Example:* `Alert: "release checklist" is registered with the rule "never abbreviate to RC". The draft uses "RC" three times; readers will take it for "release candidate".`

### 3. Challenge

One recommendation and one reason. The receiver requests an explicit answer before proceeding.

*Trigger:* a presupposition fails lookup (SCR Principle 3), a term resolves to more than one registered referent, the owner's text leaves several readings open, or a number, negation scope, condition or exception the action needs is missing (SCR Principle 5).

*Example:* `Challenge: "again" in "bug:auth-again" presupposes a prior auth bug, but no record exists. Recommend treating it as a first occurrence, because inferring recurrence would fabricate history. Confirm?`

### 4. Halt

Stop. No action until confirmed. Control passes to SCR's stop layer: recitation of the five principles and a precheck for an attended receiver, a structural gate for an unattended one.

*Trigger:* a destructive or irreversible action (deletion, full overwrite, publication, payment).

*Example:* `Halt: full overwrite of the project briefing requested. Reciting SCR principles 1–5 and running precheck before any write.`

### Markers

The stage name is the marker. There is no second vocabulary.

- In the body of a response, the stage name opens the line, capitalised, followed by a colon: `Probe:`, `Alert:`, `Challenge:`, `Halt:`.
- Where a reply carries an LNDF footer, the fired stage is recorded there in lower case as a field: `scc:probe`, `scc:alert`, `scc:challenge`, `scc:halt`.

These are two written forms of one term, selected by place, not two terms.

---

## Stage Selection

| Condition observed by the receiver | Stage |
|---|---|
| Term or reference not registered in the shared lexicon | **Probe** |
| Registered term used against a registered rule, or a forbidden form appears | **Alert** |
| Presupposition fails lookup, term resolves to several registered referents, the owner's text leaves several readings open, or a number, negation scope, condition or exception the action needs is missing | **Challenge** |
| Destructive or irreversible action requested | **Halt** → SCR |

**Registered terms are not enough.** Every term in an instruction can be registered and the instruction can still not be carried out: "tidy up the old backups" names no retention period. That is the last condition in the Challenge row, and it does not come from the lexicon. Under SCR Principle 5 the value is requested, never inferred, and the request takes the Challenge form: a recommendation, which may be to change nothing yet, and a reason. For `timeout:long`: `Challenge: "timeout:long" gives no number. Recommend leaving the timeout unchanged, because a guessed value would not be the sender's. Confirm?` A receiver whose lookups all succeed has not thereby shown that it understood.

**Escalation.** If a stage's question is unanswered, or the answer does not resolve the condition, the receiver moves up exactly one stage. It does not skip stages upward. This is the graded property: starting low keeps the cost of a mistaken concern small.

**De-escalation.** Once the condition is resolved (term registered, rule waived for this instance, presupposition confirmed), the receiver records the outcome and proceeds. It does not re-raise a resolved condition in the same session.

**Non-interactive operation.** When no one can answer:

- Probe and Alert are not asked; the condition is recorded as *pending confirmation* (an unregistered term becomes a pending lexicon entry) and work continues on the lowest-risk interpretation (SCR Principle 4). A Probe on a term whose meaning could change an action, its arguments, its precondition or its completion test is not left pending: it blocks the steps that depend on it and waits for an answer. An Alert on a rule that a pending step would break stops that step.
- Challenge and Halt block. The action is not taken; the record states what is waiting and why.

For bots, which may have a relaying bot or an owner who answers later, see *Unattended Operation*.

---

## Unattended Operation

*Stage Selection* distinguishes two situations: someone can answer, or no one can. A bot — an agent that runs from standing configuration and permissions while no person is reading — usually has three possible answerers.

Rules in this section are marked by where they hold, as in the SCR section *Unattended Receivers* (SCR v0.2). **[receiver]** rules are followed by the model and are no stronger than recitation. **[outside]** rules are held by a deterministic check or a structural gate outside the model.

| Answerer | Can answer | Typical delay |
|---|---|---|
| A relaying bot (the one that handed over the task) | Only owner-approved text the worker was not given | Seconds |
| The owner | Anything | Hours |
| No one | — | — |

### Where each stage goes

- **Probe** usually has no one to answer it. It goes to a relaying bot only when that bot holds owner-approved text the worker was not given; the relay answers by quoting that text and does not decide. A relay that passed on the whole instruction has nothing to add. If answering would mean choosing among readings the owner's text leaves open, the condition is no longer an unregistered term: it meets the Challenge row of *Stage Selection* directly, and the question goes to the owner as a Challenge. This is a different condition, not an escalation past Alert.
- **Alert** is recorded in the report. If a step the bot is about to take would break the rule in question, that step does not run: two things the owner said are in conflict, and the conflict goes to the owner as a Challenge.
- **Challenge** goes to the owner and blocks the steps that depend on it.
- **Halt** is enforced by the stop layer (SCR, structural gate): the action is absent from the bot's grants, or it is stopped before it runs until the owner confirms.

### An unanswered Probe

"The instruction does not say" closes the question to a relay. It does not make the term known. What happens next depends on whether the term affects what the bot does.

- [receiver] If the meaning of the term could change which action runs, an argument or filter passed to it, when it may run, or the test for whether it succeeded, the Probe **blocks**. The steps that depend on the term wait, and the question goes to the owner as it stands: one question, no recommendation. The bot does not invent a recommendation for a term it has no referent for.
- Leaving something out is also a reading: skipping an unknown target changes what the action covers, so it falls under this test.
- [outside] An argument that names a target, a scope or a recipient comes literally from the instruction, from a registered entry, or from the result of a read derived from them. A value with no such source is rejected.
- Otherwise — the term appears only in explanation, or a registered rule gives a fallback that covers this use — the Probe is recorded as pending and work continues.
- A term still pending on a later run becomes blocked.

### Run reports

In conversation, at most one stage fires per response. A bot run may meet several conditions before anyone reads anything. Its report lists every stage raised, one per line in its stage's form, and says separately which are still open:

```
Probe: "report-fmt" is not registered — is it the helper under tools/, or a new name?
Challenge: the instruction says "keep the last 3 backups", but 5 exist and none is dated. Recommend deleting nothing, because the retention rule cannot be applied without dates. Confirm?
Open: both. The Probe blocks the export step; the Challenge blocks the cleanup step.
```

- Only open items are pending or blocked. The one-stage-per-response rule applies to live exchanges, not to report entries.
- [outside] A result that depends on an open item is marked **provisional**. A provisional result cannot satisfy a precondition for a destructive or irreversible action, in any run or bot. A result that depends on nothing open is not marked.
- Provisional says a result rests on an open question. Unverified (SCR, *Reports are claims*) says no independent check confirmed it. A result can be either, both or neither.
- Where an LNDF footer is used, its `scc:` field records the highest stage still open.
- A report mode for the conformance validator is planned.

### Blocked means visible

A Challenge or a blocked Probe that waits where the owner never looks is a silent failure.

- [outside] A report with a blocked item goes where the owner is known to read, stating what is waiting and why. So does one whose pending items pass a number the owner set.
- [outside] A later scheduled run first checks whether an open item has been answered. If nothing has changed, it does not announce the item again, and only the steps that depend on it stay stopped. Other steps proceed only if the instruction allows the work to be finished in part and they change different things.

### Bounded exchanges and runs

Bots can return work to each other without end.

- [outside] Counters the owner set in advance cap three things: returns of work from a relaying bot to a worker (for example two; the third goes to the owner), questions about the same condition, and runs started by a bot's own output, directly or through another bot.
- Ceilings on steps, spend and time within one run are held by the stop layer (SCR, *Minimums*).

### The lexicon between bots

- [outside] `lookup` and `rules` read from a store the owner controls and bots cannot write. A bot may note a pending entry in its own area. Registration is the owner's: a system that can ask about a term but cannot register one cannot rewrite the shared context it is checked against.
- [receiver] Matching against registered entries applies to every term: a registered rule on an ordinary word such as "production" or "stale" binds like any other.
- [receiver] Probes for unregistered terms are raised for proper names and for terms that meet the test above. Applied to every word, Probes swamp the report.
- `rules(id)` includes the record of decisions in force, so that a bot can apply a standing decision the instruction did not repeat. *(observed)*

### Basis

Rules marked *(observed)* come from operation. The rest were adopted from design review and have not yet been exercised; treat them as tentative. This section fixes who answers each stage and what form the record takes. How a bot is started, where its records live and how bots message each other differ by product and are left to the operator.

---

## Shared Lexicon Interface

SCC depends on a **shared lexicon**: a registry of the terms, names and references that the two parties have registered as mutually known, together with any rules attached to them. The lexicon is the enumerated answer to the question SCR's Principle 1 leaves open — *what, beyond universal facts, may this receiver treat as known?*

An entry has an identifier, the forms registered for it, the forms registered as forbidden, and any rules attached to it. Every spelling, script and abbreviation that should match is listed as a form; nothing is matched by transliteration, inflection or guess.

```
lookup(span)  → unregistered | registered(id) | ambiguous(id, id, ...) | forbidden(id)
rules(id)     → constraints attached to the entry (may be empty)
```

`lookup` takes a span of text the receiver has picked out and compares it with the registered forms.

The four results answer two questions at once: how many entries the span matches (none, one, several), and whether the matched form is a forbidden one. The count is settled first. A span that matches exactly one entry returns `forbidden(id)` if it is a forbidden form of that entry and `registered(id)` otherwise. A span that matches more than one entry in any way returns `ambiguous`, listing each entry and whether the span is a registered or a forbidden form of it. A forbidden form among the candidates does not make the result `forbidden`: which rule applies is not known until the entry is. If `RC` is forbidden for "release checklist" and also registered for "release candidate", it is `ambiguous` until the context or the owner settles which is meant.

The interface is necessary, not sufficient. Three things stay with the receiver, and this version does not make them mechanical:

- **Picking out spans.** Text does not arrive cut into terms, least of all in languages written without spaces. Finding an unregistered name in running text is a judgement, not a lookup.
- **Judging a violation.** `rules(id)` returns the constraints; whether the use at hand breaks one is decided by the receiver.
- **Checking a presupposition.** A Challenge arises from the receiver's own reading of what a statement takes for granted, checked against the record.

Stage Selection uses the results of the two calls as inputs. It is not a function of them alone.

**Registration is the owner's act.** A receiver may propose candidate entries, each with the place it was found, from material the owner controls: the owner's records, the names in a repository, the owner's own earlier statements. It does not propose from its own earlier replies or from third-party text. The owner confirms the exact entries, forms and rules shown. Accepting "whatever this document implies" is inference, not registration.

**A lexicon identifies its owner.** It lists names, relations and forbidden forms. A receiver is given the entries a lookup matched, not the whole lexicon, and neither is written to logs by default.

**Existing forms.** A lexicon does not need a new format. Terminology standards separate a concept from the terms that name it (ISO 704, ISO 1087) and carry identifiers, preferred and alternative labels and term status between tools (W3C SKOS; TBX, ISO 30042, whose term status distinguishes preferred, admitted and deprecated terms). OMG SBVR separates a vocabulary from the rules written in it. Prose linters keep accepted and rejected terms in plain files (Vale vocabularies, textlint `prh` dictionaries), which can serve as import formats. Glossary files kept for coding agents, glossary servers reached over the Model Context Protocol, and terminology layers already check text against a reviewed vocabulary; among them, agent-lexicon returns a three-way result (resolved, ambiguous, unknown) and holds a tool call on ambiguity. A lexicon specification for SCC should map onto these forms, not replace them. What SCC adds to them is stated under *Related Work*.

**Not specified in this version:** where a lexicon is stored and in what notation, matching beyond the registered forms, the structure of rules, and versioning. These will be specified once a working lexicon exists. Whether that specification stands alone or becomes a layer of LNDF is open.

**Until a lexicon exists**, the manual rule *"an undefined marker or term is confirmed before use, never improvised"* stands in for `lookup`: every unknown term is a Probe. Alerts and Challenges still arise from rules and presuppositions stated in the conversation or in the receiver's standing instructions.

---

## Relationship to SCR and LNDF

SCR, SCC and LNDF form one lifecycle:

```
SCR  (stop layer)      →  SCC  (confirm layer)        →  LNDF  (record layer)
must ask                  must confirm what is shared    must record the decision
```

| Layer | Role | Fires on | Output |
|---|---|---|---|
| **SCR** | Stop before destructive action; apply the five principles | Destructive trigger | Stop or proceed |
| **SCC** | Confirm interpretation, presupposition and limits at a graded level | Lexicon state, presupposition state, missing precision, action type | One of four stages |
| **LNDF** | Record the judgment behind a decision in a fixed notation | A decision | An LNDF record; in conversation, a short footer on the reply |

SCR's *must ask* says nothing about *how*. That *how* is SCC's jurisdiction — a boundary between the two, not a gap in either.

---

## Empirical Foundation

SCC is not derived from formal logic. It is derived from the convergent evolution of confirmation protocols in safety-critical fields, each of which independently arrived at graded, structured, spoken-aloud confirmation:

| Field | Protocol | What SCC takes from it |
|---|---|---|
| Aviation | Crew Resource Management; PACE | Graded assertiveness across an authority gradient |
| Medicine | SBAR (Situation, Background, Assessment, Recommendation) | Fixed structure for handing over a concern |
| Healthcare teamwork training | TeamSTEPPS (CUS, two-challenge rule, check-back) | Raising a concern a second time, and escalating, when it is not acknowledged |
| Railways, construction | Pointing and calling (指差喚呼) | Making a confirmation physical and audible |
| Nuclear operations | Three-way communication | Read-back as error detection |
| Maritime | IMO Standard Marine Communication Phrases | Controlled vocabulary for high-stakes exchange |

The design premise: a control that works on a fallible human interpreter of natural language works on an LLM. What does not transfer is channel physics (the phonetic alphabet exists because of acoustics) and social mechanics (anonymous reporting exists because of fear of punishment). What does transfer is everything cognitive — above all the authority gradient, whose LLM counterpart is sycophancy.

This premise is shared across the SCR/SCC/LNDF family and is named **EFA** — Empirical Framework Architecture.

---

## Related Work

The parts of SCC have precedents. This section names them and states what SCC adds.

**Asking before acting.** When an LLM agent should ask is an active research question. Benchmarks measure whether models detect ambiguity and ask (CLAMBER; *Learning to Ask*; HiL-Bench; MuddleBench, which varies ambiguous wording and missing information separately), study at which point of a long task a question helps (*Ask Early, Ask Late, Ask Right*), and find that models start grounding less often than people do (*Navigating Rifts in Human-LLM Grounding*). KnowNo ties a planner's uncertainty to a request for help. This work studies *whether and when* to ask. SCC fixes *in what form*, and what waits in the meantime.

**Settling meaning first.** A definition-first architecture (DF-SSMA) detects high-risk ambiguous terms and either locks a definition or asks, before retrieval and reasoning. It is the closest published design to the Challenge stage.

**Gates on actions.** Runtime enforcement frameworks (AgentSpec) and platform features (SignalWire semantic gates) hold a tool call until a condition is checked or a person confirms. These implement what SCR calls a structural gate. SCC decides what is said at the gate.

**Terminology layers.** See *Existing forms* under *Shared Lexicon Interface*.

**Grounding and speech acts.** That parties must establish enough shared understanding before they proceed is the subject of grounding theory (Clark & Brennan; Traum's computational grounding acts) and of mixed-initiative interaction (Horvitz). Agent communication languages (KQML, FIPA ACL) gave an agent's "not understood" and "refuse" a type decades ago, and conversation-for-action (Winograd & Flores) modelled what stays pending after a breakdown.

**Human factors applied to agents.** Besides the protocols under *Empirical Foundation*, a recent preprint argues that the divergence between what an operator holds and what an agent holds is a failure class long managed in aviation and process control (*Operating Across the Gap*).

**What SCC adds.** A receiver-side combination: four graded stages taken from PACE, each with a countable form; an owner-governed lexicon whose lookup result selects the stage; and, for unattended agents, blocking of the steps that depend on an unresolved term. No published work was found that applies PACE or graded assertiveness to an LLM receiver in this way (searches in English, Japanese and Chinese, December 2026).

**What SCC does not claim.** It is not the first protocol that makes an agent establish shared understanding before acting. Conformance to the forms does not guarantee a safe interpretation: choosing the stage, judging that a term bears on an action and checking a presupposition remain the receiver's judgement (see *Shared Lexicon Interface*), and a well-formed message can carry the wrong stage. Most rules in *Unattended Operation* have not been exercised (see *Basis*), and nothing yet measures how often SCC stops what should have run, or runs what should have stopped.

---

## Applicability

SCC applies wherever SCR applies — any exchange between parties with shared prior context — and is most useful where an agent acts on its interpretation:

- LLM assistants and agent frameworks (before tool calls, edits, deletions, publications)
- Multi-agent systems and always-on bots (before one agent acts on another's abbreviated instruction)
- Voice interfaces and physical AI (before executing a command with an unresolved referent)
- Human–human structured communication under time pressure

---

## Conformance

A deterministic validator for the form of the four stages is in [`conformance/`](conformance/). It checks what can be counted — markers, sentence and question counts, the presence of a recommendation and a reason — and leaves judgement to the reader. It does not check lexicon behaviour or run reports.

A response that passes has the right form. Passing does not show that the right stage was chosen, and it authorizes nothing: a step blocked by a Challenge, a Halt or a blocking Probe resumes on the answer of the party the stage was addressed to, never on a validated message.

---

## References

Protocols:

- Besco, R.O. — PACE: Probe, Alert, Challenge, Emergency action (aviation CRM)
- Royal College of Obstetricians and Gynaecologists — PACE (Probe, Alert, Challenge, Escalate) as adopted in clinical practice
- Leonard, M., Graham, S. & Bonacum, D. (2004). *The human factor: the critical importance of effective teamwork and communication in providing safe care.* Quality and Safety in Health Care. — SBAR
- International Maritime Organization (2001). *Standard Marine Communication Phrases.*
- Agency for Healthcare Research and Quality. *TeamSTEPPS.* https://www.ahrq.gov/teamstepps-program/index.html

LLM behaviour that SCC is designed against:

- Sharma, M. et al. (2023). *Towards Understanding Sycophancy in Language Models.* arXiv:2310.13548
- Kadavath, S. et al. (2022). *Language Models (Mostly) Know What They Know.* arXiv:2207.05221
- Xiong, M. et al. (2023). *Can LLMs Express Their Uncertainty?* arXiv:2306.13063

When an agent should ask:

- Ren, A.Z. et al. (2023). *Robots That Ask For Help: Uncertainty Alignment for Large Language Model Planners* (KnowNo). arXiv:2307.01928
- Zhang, T. et al. (2024). *CLAMBER: A Benchmark of Identifying and Clarifying Ambiguous Information Needs in Large Language Models.* arXiv:2405.12063
- Wang, W. et al. (2024). *Learning to Ask: When LLM Agents Meet Unclear Instruction.* arXiv:2409.00557
- Shaikh, O. et al. (2025). *Navigating Rifts in Human-LLM Grounding: Study and Benchmark.* arXiv:2503.13975
- Trinh, T. et al. (2026). *HiL-Bench (Human-in-Loop Benchmark): Do Agents Know When to Ask for Help?* arXiv:2604.09408
- Gulati, A. et al. (2026). *Ask Early, Ask Late, Ask Right: When Does Clarification Timing Matter for Long-Horizon Agents?* arXiv:2605.07937
- Chen, B. et al. (2026). *MuddleBench: Benchmarking LLM Agents Across Surface Ambiguity and Information Completeness.* arXiv:2612.05041

Nearby designs and implementations:

- *Right Answer, Wrong Question: Semantic Hallucination and a Definition-First Architecture for Personalized AI* (DF-SSMA) (2026). Zenodo. https://zenodo.org/records/20652517
- Wang, H., Poskitt, C.M. & Sun, J. (2025). *AgentSpec: Customizable Runtime Enforcement for Safe and Reliable LLM Agents.* arXiv:2503.18666
- SignalWire. *Semantic gates.* https://signalwire.com/docs/platform/ai/semantic-gates
- SkeinRank. *agent-lexicon.* https://github.com/SkeinRank/agent-lexicon
- *Operating Across the Gap: Head-State, Visible-State, and the Discipline a Volatile Substrate Requires* (2026). Zenodo. https://doi.org/10.5281/zenodo.21253991

Grounding, initiative and agent communication:

- Clark, H.H. & Brennan, S.E. (1991). *Grounding in communication.* In *Perspectives on Socially Shared Cognition.*
- Traum, D.R. (1994). *A Computational Theory of Grounding in Natural Language Conversation.* PhD thesis, University of Rochester.
- Horvitz, E. (1999). *Principles of Mixed-Initiative User Interfaces.* CHI '99.
- Finin, T. et al. (1994). *KQML as an Agent Communication Language.* CIKM '94.
- Foundation for Intelligent Physical Agents (2002). *FIPA Communicative Act Library Specification* (SC00037J).
- Winograd, T. & Flores, F. (1986). *Understanding Computers and Cognition.*

Terminology:

- ISO 704:2022, *Terminology work — Principles and methods*; ISO 1087:2019, *Terminology work and terminology science — Vocabulary*
- ISO 30042:2019, *TermBase eXchange (TBX)*
- W3C (2009). *SKOS Simple Knowledge Organization System Reference.* https://www.w3.org/TR/skos-reference/
- Object Management Group. *Semantics of Business Vocabulary and Business Rules (SBVR).* https://www.omg.org/spec/SBVR/
- Vale, *Vocabularies*, https://vale.sh/docs/keys/vocab ; textlint-rule-prh, https://github.com/textlint-rule/textlint-rule-prh

Theoretical basis shared with SCR: Grice (1975), Austin (1962), Searle (1969) — see the [SCR specification](https://github.com/moncface/scr).

---

## Specification Governance

This specification is maintained by Hiroaki Tachibana ([moncface](https://github.com/moncface)).

- Change proposals: Submit via GitHub Issues
- Final decision authority: The maintainer (BDFL model)
- Versioning: Semantic versioning (current: v0.1)
- Canonical URL: This README is the authoritative specification

---

## License

Specification and documentation: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

The concepts described are freely available for use, adaptation, and extension with attribution.

---

*Hiroaki Tachibana / [moncface](https://github.com/moncface)* *December 2026*
