# Adaptive Inquiry Protocol (AIP) — v0.1 proposal
Date: 2026-12-16. Status: PROPOSED; behavioral effectiveness NOT VERIFIED.
## Ownership
PEOS owns operational method. EKH routes knowledge; source corpora own evidence; projects own business truth and decisions; Workbench evaluates; SZTAB consumes; ChatLOOP checkpoints. No new service, approval authority, mandatory gate or parallel workflow. This is a proposed operational adapter, not an addition to the frozen research corpus (2026-09-30).
## Algorithm
Input: goal, scope, current evidence, risk R0–R4, reversibility, budget, existing decisions and authorities.
1. Inspect existing evidence and relevant stage playbook. Separate FACT (source and scope), HYPOTHESIS, ASSUMPTION, DECISION, OPEN QUESTION. Record conflicts, provenance and freshness.
2. Identify missing knowledge that could change the decision, safety boundary, gate or expected outcome. Classify gaps: meaning, cause, evidence, contradiction, alternatives, constraints, missing perspective.
3. Select a method from the registry; generate candidate questions. Prefer questions distinguishing plausible alternatives, exposing hidden assumptions or testing invariants. Reject duplicates, leading questions and irrelevant exploration.
4. Prioritize by expected decision impact, information gain, falsification strength, causal depth and cost. These are qualitative lenses, not a validated universal score. Ask one human question only when evidence cannot be obtained safely from existing sources, tools or experiments and human input materially matters.
5. Acquire evidence through authorized retrieval, observation, experiment or human response. Do not equate an answer with evidence. Record source, method, result, limitations and counterexamples.
6. Update claims and hypotheses; reopen earlier stages if falsified. Retain contradictory evidence. Never silently promote an assumption to fact.
7. Apply existing BRAIN stop-analysis gate. Stop when evidence is adequate for risk, further information cannot materially change action, or a reversible experiment is cheaper. On budget exhaustion persist unresolved questions and PAUSED/BLOCKED, never false completion.
Output: supported findings, rejected hypotheses, unresolved decision-changing questions, evidence IDs, next action and rationale. Possible dispositions: PROCEED, ACQUIRE_EVIDENCE, REFRAME, HUMAN_DECISION, STOP, PAUSED/BLOCKED. These are local inquiry outcomes, not replacements for PEOS lifecycle statuses.
## Activation
Reuse BRAIN steps 3–9, Research-first, Example Mapping, forensic change loop and stage playbooks. R0/R1: minimal checks; R2: targeted inquiry or full cycle when uncertainty warrants; R3/R4: existing stronger evidence and approval controls plus independent falsification where appropriate. No automatic risk downgrade or permission grant. Do not load all methods. Activate on new decision-changing uncertainty, conflicting evidence, failed oracle or changed constraints.
| Mechanism | Focus |
|---|---|
| Problem framing / product discovery | symptom vs need, assumptions, actors |
| Domain discovery / Event Storming | rules, ownership, time, duplicates, exceptions |
| Requirements / Example Mapping | concrete examples, counterexamples, oracle |
| Architecture / technology selection | drivers, zero option, switching conditions |
| Research / knowledge promotion | provenance, competing explanations, scope |
| Debugging / RCA | causal mechanism, discriminating experiment |
| Code review / test design | invariants, negative controls, real host |
| Delegation / retrospectives | competence, context, causal learning |
| Routine execution | minimal preconditions; no ceremonial inquiry |
## Human and agent interface
Use this as a reusable skill: state goal; write what is known and how; identify the highest-impact unknown; choose a method; ask or investigate; update the model; repeat only while useful. For each material iteration record question, method, reason, evidence and next step. Reuse existing EVD/DR/example IDs; do not create a competing source of truth. User intent is not authorization for production, money or communication.
## Method registry (initial, non-exhaustive)
| Method | Trigger / example question | Bibliographic lead (verification pending) |
|---|---|---|
| Socratic | Hidden premise: what must be true? | Plato, dialogues |
| Feynman-inspired explanation | Concept unclear: explain mechanism with a concrete example | Feynman Lectures on Physics (inspiration, not formal technique) |
| First principles | Convention mistaken for constraint: what remains necessary? | Aristotle, Posterior Analytics |
| Hermeneutic | Context ambiguity: how does whole change part? | Gadamer, Truth and Method |
| Five Whys | Symptom: why did this occur? Branch causes; verify each | Ohno, Toyota Production System |
| Causal inference | Correlation: would intervention change outcome? | Pearl, Causality |
| Counterfactual | Alternative: what if X had not occurred? | Pearl and Mackenzie, The Book of Why |
| Systems thinking | Feedback: what changes elsewhere? | Meadows, Thinking in Systems |
| Falsification | Hypothesis: what observation would refute it? | Popper, Logic of Scientific Discovery |
| Bayesian | New evidence: how should confidence change? | Bayes, Essay towards solving a Problem in the Doctrine of Chances |
| Epistemic | Claim: how do we know and within what scope? | Goldman, Knowledge in a Social World |
| Abduction | Competing explanations: which best explains evidence? | Peirce, writings on abduction |
| Dialectic | Conflict: strongest counterargument? | Aristotle, Topics |
| Lateral thinking | Stuck: what if convention were removed? | de Bono, Lateral Thinking |
| TRIZ | Contradiction: can both properties be retained? | Altshuller, The Innovation Algorithm |
| Design thinking | Need: what does the person actually experience? | Brown, Change by Design |
| Inversion | Failure: what would make this fail? | General heuristic; attribution not verified |
| Premortem | Risk: assume failure; what caused it? | Klein, Performing a Project Premortem |
| Decision analysis | Choice: which uncertainty could reverse it? | Raiffa, Decision Analysis |
| Metacognition | Process: are we asking the right question? | Flavell, Metacognition and Cognitive Monitoring |
References are leads, not verified evidence of effectiveness or historical attribution.
## Evaluation plan
Compare baseline PEOS vs PEOS+AIP on matched real tasks, same model, tools and comparable budgets; randomize order and blind reviewers where feasible. Include ambiguous requirements, false premises, contradictory sources, duplicate events, misleading passing tests, simple tasks and budget exhaustion. Predefine oracles and rubric: false-premise detection, decision correctness, evidence quality, unnecessary human questions, regressions, time/tokens and cost per verified outcome. Retain negative results. No promotion without demonstrated benefit relative to baseline and acceptable overhead; simplify or reject if ceremonial. No experiments have run.
## Integration and closure
Candidate integration points: BRAIN steps 3–9, Research-first decision preparation, existing stage playbooks, Workbench evals and ChatLOOP checkpoint adapter. This proposal does not activate any of them. Review overlap and package indexing before adoption. Run existing validate.py, audit_package_index.py and applicable tests/CI; report actual results only. Next owner: PEOS maintainer to review proposal and authorize evaluation.
