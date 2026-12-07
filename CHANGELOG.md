# Changelog

All notable changes to the SCC specification are recorded here.
Versioning follows semantic versioning.

## v0.1 — 2026-12

First publication.

### Decided

- **Stage names**: Probe / Alert / Challenge / Halt, adopted from PACE (aviation CRM; medical variant *Escalate*). The final stage is renamed Halt because it hands control to SCR.
- **Markers**: the stage name is the marker. Body form is capitalised with a colon (`Probe:`); footer form is lower case as a field (`scc:probe`). These are two written forms of one term, selected by place.
- **Stage Selection**: a four-row table keyed on shared-lexicon state (unregistered / registered-with-conflict or forbidden form / lookup-failed, ambiguous, owner text with several open readings, or a value the action needs is missing) and action type (destructive → Halt). Escalation moves exactly one stage; de-escalation on resolution; non-interactive rules for each stage.
- **Channel**: the confirmation is spoken at the head of the response body; an LNDF footer, where used, records only the stage that fired.
- **Form constraints**: each stage has a countable form (Probe = one question in one sentence; Alert = concern + consequence in at most two sentences; Challenge = one recommendation + one reason; Halt = stop and hand off). Countable so that it can be linted.
- **Non-interactive operation**: a Probe on a term that could change an action, its arguments, its precondition or its completion test blocks instead of staying pending; an Alert on a rule that a pending step would break stops that step.

### Added

- **Shared Lexicon Interface**: `lookup(span)` returning unregistered / registered / ambiguous / forbidden, and `rules(id)`. The section states what the interface does not do (picking out spans, judging a violation, checking a presupposition), that registration is the owner's act, and that a lexicon identifies its owner.
- **Unattended Operation**: where each stage goes when the receiver is a bot, what an unanswered Probe does, run reports, visibility of blocked items, bounds on exchanges, and the lexicon between bots. Most of these rules come from design review and are marked tentative; the ones seen in operation are marked *(observed)*.
- **Conformance**: a deterministic validator for the form of the four stages (`conformance/validate.py`).
- Empirical Foundation table (CRM/PACE, SBAR, pointing-and-calling, three-way communication, IMO SMCP) and the EFA premise.
- References to the LLM behaviour the framework is designed against (sycophancy, calibration, confidence elicitation).
- **Related Work**: the precedents for each part of SCC (research on when an agent should ask, definition-first and gated-action designs, terminology layers, grounding theory and agent communication languages), what SCC adds (the receiver-side combination of graded stages, countable forms, an owner-governed lexicon and blocking of dependent steps) and what it does not claim (priority, or a safety guarantee from form conformance).
- **Lexicon, two questions in one result**: `lookup` settles how many entries a span matches before whether the form is forbidden; a forbidden form among several candidates is `ambiguous`, not `forbidden`.
- **Lexicon, existing forms**: the standards and tools a lexicon specification should map onto (ISO 704/1087, SKOS, TBX, SBVR, prose-linter dictionaries, existing terminology layers).
- **Limits stated**: a Probe's question does not propose an action; a missing number, negation scope, condition or exception is raised as a Challenge (SCR Principle 5), even when every term is registered; passing the validator shows form only and never authorizes a blocked step to resume.

### Open

- The lexicon itself: storage and notation, matching beyond registered forms, the structure of rules, versioning; and whether it is published as its own specification or as a layer of LNDF.
- A report mode for the validator (run reports list several stages).
- Measurement: how often a receiver following SCC stops what should have run, and runs what should have stopped.
- References that depend on a shared position, not on the lexicon ("this", "the earlier one", "above", "now"): they resolve against the record of the exchange, and are unresolved when the position is not shared (a new session, a later reader). Whether resolving them belongs to `lookup` or to a separate call is left to the next version.
