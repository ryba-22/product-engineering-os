# Bounded evidence records

Each heading is a candidate, not an adopted rule. Source observations are paraphrases; transfer to agents is a hypothesis. Read the indicated source portion and limitations.

## EX-001 — R25 (EXTEND)

[Kahneman & Klein, Conditions for intuitive expertise (2009)](https://pubmed.ncbi.nlm.nih.gov/19739881/) — conceptual synthesis. Reviewed: Abstract, PMID 19739881.

Source observation: A reliable intuitive judgment depends on predictable regularities and opportunities to learn them; confidence alone does not establish accuracy.
Transfer hypothesis: Use recognition only when observed cues map to a verified prior case and feedback is relevant; otherwise diagnose or test.
Limit: Human expertise is not LLM intuition; no inference that model confidence is calibrated.
Existing related knowledge: 00-core/research-first-decisions.md.

## EX-002 — R25 (EXTEND)

[Hoffman, Crandall & Shadbolt, Critical Decision Method (1998)](https://doi.org/10.1518/001872098779480442) — methodology case study. Reviewed: Publisher abstract: multiple-pass retrospective interview and representations.

Source observation: Retrospective probes can elicit decision points, situation assessments and requirements from experienced practitioners.
Transfer hypothesis: Ask about concrete events, cues, alternatives, expected outcome and surprise; record source and uncertainty.
Limit: Retrospection may distort actual cognition; complement interviews with contemporaneous evidence.
Existing related knowledge: 06-modules/product-discovery/PLAYBOOK.md.

## EX-003 — R25 (EXTEND)

[Chi, Feltovich & Glaser, Physics problem categorization (1981)](https://www.sciencedirect.com/science/article/abs/pii/S0364021381800298) — primary experiments. Reviewed: Abstract: four experiments, sorting and protocols.

Source observation: Experts and novices organize problem representations differently.
Transfer hypothesis: Test recognition of structural similarity across contrasting surface descriptions, not vocabulary matching.
Limit: Physics tasks and human learners; no proof of transfer to coding agents.
Existing related knowledge: 00-core/adaptive-workflow-router.md.

## EX-004 — R25 (SCOPE)

[Naturalistic decision making review (2001)](https://onlinelibrary.wiley.com/doi/10.1002/bdm.381) — review. Reviewed: Abstract: contributions and research limitations.

Source observation: NDM models emphasize recognition and decisions in real contexts while prescriptive validation remained a challenge.
Transfer hypothesis: Use a recognized response only under documented validity conditions; keep alternative/falsifier.
Limit: Review is historical; not every NDM prescription empirically validated.
Existing related knowledge: 00-core/research-first-decisions.md.

## EX-005 — R26 (SUPPORT)

[Gigerenzer & Goldstein, Fast and frugal reasoning (1996)](https://pubmed.ncbi.nlm.nih.gov/8888650/) — simulation study. Reviewed: Abstract: comparison of inference algorithms.

Source observation: A simple one-reason heuristic can match more complex procedures in selected simulation environments.
Transfer hypothesis: Prefer a cheap sufficient rule where its discriminating cues and error cost are established.
Limit: Not universal superiority of simple models; simulation distribution matters.
Existing related knowledge: 00-core/risk-model.md.

## EX-006 — R26 (EXTEND)

[Value of Information Analysis in Models to Inform Health Policy (2022)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7612603/) — methodological review. Reviewed: Value of Information Methods: overview; EVPI, EVSI, ENBS sections.

Source observation: The value of further data is its expected improvement in decisions; net sample value subtracts research cost.
Transfer hypothesis: Name a decision-changing uncertainty, calculate value if probabilities/losses are defensible, otherwise use qualitative switching criteria.
Limit: A quantitative result needs credible utilities, probabilities and feasible alternatives; do not monetize noncompensable constraints.
Existing related knowledge: 00-core/research-first-decisions.md.

## EX-007 — R26 (SUPPORT)

[HM Treasury MCDA guidance (2024)](https://www.gov.uk/government/publications/green-book-supplementary-guidance-use-of-multi-criteria-decision-analysis/use-of-multi-criteria-decision-analysis-in-options-appraisal-of-economic-cases) — official method guidance. Reviewed: What is MCDA, Green Book advice and sensitivity/swing weighting.

Source observation: Screen options against critical success factors first; proper multi-criteria analysis examines tradeoffs and sensitivity rather than arbitrary weights.
Transfer hypothesis: Eliminate infeasible choices, test dominance, use owner-elicited tradeoffs only if multiple credible options remain.
Limit: UK public economic appraisal scope; not mandatory for all software decisions or a substitute for cost-benefit analysis.
Existing related knowledge: 06-modules/system-architecture/DECISION-PROTOCOL.md.

## EX-008 — R26 (EXTEND)

[Klein, Project Premortem](https://www.oreilly.com/library/view/on-time-and/9781633691605/04_Guide/Text/14-chap5.xhtml) — practitioner method. Reviewed: Publisher excerpt: prospective hindsight and dissent.

Source observation: Imagining a failed project can surface reservations that people otherwise suppress.
Transfer hypothesis: For material plans collect independently named failure scenarios before group synthesis; map to observations and mitigations.
Limit: An imagined failure is a hypothesis, not a probability or confirmed cause; original prospective-hindsight study not reviewed.
Existing related knowledge: 00-core/research-first-decisions.md.

## EX-009 — R27 (EXTEND)

[Hernan et al., Target trial framework (2025)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11936718/) — causal methodology. Reviewed: Abstract and protocol/estimand discussion.

Source observation: A precise causal question specifies the intervention, eligible population, comparison, follow-up, outcome and estimand; observational emulation still needs identifying assumptions.
Transfer hypothesis: Define the comparison and time zero before claiming a feature caused improvement; track selection, confounding and concurrent changes.
Limit: Health-study framework adapted, not proof that software observational telemetry identifies causation.
Existing related knowledge: 06-modules/product-discovery/PLAYBOOK.md.

## EX-010 — R27 (SUPPORT)

[Strong Inference in Mathematical Modeling (2016)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4956646/) — methodological discussion. Reviewed: Section 2, alternatives and discriminating experiment.

Source observation: Competing hypotheses and tests with divergent predicted results can eliminate mistaken lines of inquiry.
Transfer hypothesis: For a bug or uncertain mechanism, specify rival causes and observations expected under each; include a positive/negative control.
Limit: A test may fail due to oracle or setup, not hypothesis; no claim that every phenomenon is decisively falsifiable in one test.
Existing related knowledge: 00-core/research-first-decisions.md.

## EX-011 — R27 (SUPPORT)

[CEBMa Evidence-Based Management tools](https://www.cebma.org/resources/tools) — method guidance. Reviewed: Toolbox ASK and APPLY entries.

Source observation: Evidence should be assessed for its applicability and consequences in the decision context.
Transfer hypothesis: Combine scientific evidence, local facts, practitioner evidence and stakeholder values without treating them as interchangeable.
Limit: Stakeholder preference is authority for value choices, not proof of factual mechanism; toolkit not an empirical effect study.
Existing related knowledge: 06-modules/product-discovery/PLAYBOOK.md.

## EX-012 — R28 (EXTEND)

[PRISMA 2020 statement (2021)](https://www.bmj.com/content/372/bmj.n71) — reporting guideline. Reviewed: Abstract and rationale, 27-item checklist description.

Source observation: Review reporting should expose the question, search/selection methods and findings.
Transfer hypothesis: Log search strings, dates, selection, exclusions, extraction extent and limitations; do not label a discovery sweep systematic.
Limit: PRISMA is reporting guidance, not proof of study quality or comprehensive retrieval.
Existing related knowledge: 01-governance/source-delta-pipeline.md.

## EX-013 — R28 (EXTEND)

[PRISMA extension for Scoping Reviews](https://equator-network.org/reporting-guidelines/prisma-scr/prisma-scr-checklist.html) — reporting guideline. Reviewed: Checklist items on eligibility, sources and appraisal.

Source observation: Scoping reviews can map heterogeneous evidence; if appraisal is performed it must be described.
Transfer hypothesis: Separate mapping unknown terrain from estimating an intervention effect; choose appropriate inclusion criteria.
Limit: A scoping map does not establish intervention efficacy, and checklist completion is not validation.
Existing related knowledge: 01-governance/source-delta-pipeline.md.

## EX-014 — R28 (EXTEND)

[JBI Manual, How to conduct a scoping review (updated 2026-08-27)](https://jbi-global-wiki.refined.site/space/MANUAL/355862619/10.2%2BHow%2Bto%2Bconduct%2Ba%2Bscoping%2Breview) — methods manual. Reviewed: Nine-step framework and protocol development table.

Source observation: Specify questions, eligibility and approach before selecting/extracting evidence; involve knowledge users.
Transfer hypothesis: For a new field use a bounded protocol, query families, charting and stakeholder relevance; preserve deviations.
Limit: This pass is not a JBI-compliant scoping review; no dual screening or comprehensive databases.
Existing related knowledge: 01-governance/source-delta-pipeline.md.

## EX-015 — R28 (EXTEND)

[Cochrane Handbook ch. 14, GRADE](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-14) — methods manual. Reviewed: Certainty considerations and documentation requirement.

Source observation: Certainty about an outcome depends on bias, inconsistency, indirectness, imprecision and publication bias.
Transfer hypothesis: Appraise evidence per claim and target context; explicitly downgrade transfer claims and avoid pooling unlike outcomes.
Limit: Adapt appraisal dimensions, do not claim formal GRADE for software/design research or derive numeric certainty from checklist.
Existing related knowledge: 01-governance/knowledge-lifecycle.md.

## EX-024 — R32 (EXTEND)

[Meadows, Leverage Points](https://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/) — conceptual essay. Reviewed: Feedback and information-flow examples.

Source observation: Changing access to information, rules or feedback can alter system behavior beyond tuning parameters.
Transfer hypothesis: Consider process, decision rights and feedback changes before building software or adding automation.
Limit: A heuristic hierarchy is not universal; delay, incentives and consequences need local evidence.
Existing related knowledge: 00-core/research-first-decisions.md.

## EX-025 — R32 (EXTEND)

[Rasmussen, Risk management in a dynamic society (1997)](https://www.sciencedirect.com/science/article/pii/S0925753597000520) — theoretical review. Reviewed: Abstract: cross-level control, adaptive constraints.

Source observation: Risk arises in interacting organizational levels; work adapts under changing pressures and constraints.
Transfer hypothesis: Model local incentives, boundaries and escalation rather than assuming operator error is the sole cause.
Limit: Conceptual safety model; not a quantitative prediction of incidents.
Existing related knowledge: 06-modules/system-architecture/DECISION-PROTOCOL.md.

## EX-026 — R32 (EXTEND)

[Hutchins, Cognition in the Wild (1995)](https://pages.ucsd.edu/~ehutchins/citw.html) — author book introduction. Reviewed: Author account of naval navigation fieldwork and chapter descriptions.

Source observation: Navigation is studied as coordinated cognitive work distributed across roles and artifacts.
Transfer hypothesis: Map who observes, transforms, owns, checks and acts on information; preserve unique evidence before synthesis.
Limit: Introduction read, not full book; analogy to agent teams unvalidated.
Existing related knowledge: 00-core/adaptive-workflow-router.md.

## EX-027 — R32 (SUPPORT)

[Columbia accident inquiry, congressional hearing (2003)](https://www.govinfo.gov/content/pkg/CHRG-108hhrg89216/html/CHRG-108hhrg89216.htm) — official investigation testimony/report excerpt. Reviewed: Executive summary: historical and organizational factors.

Source observation: Investigation attributed importance to management and organizational factors as well as physical cause.
Transfer hypothesis: Incident review should examine escalation, incentives, evidence flows and system constraints, not only fix a defective component.
Limit: Specific historical case; no inference of same causes in another organization.
Existing related knowledge: 06-modules/system-architecture/DECISION-PROTOCOL.md.

## EX-032 — R34 (EXTEND)

[Gick & Holyoak, Analogical transfer (1983)](https://www.sciencedirect.com/science/article/pii/0010028583900026) — primary experiments. Reviewed: Abstract: analog stories and transfer.

Source observation: Comparing multiple examples supported abstract schema induction and transfer in the studied tasks.
Transfer hypothesis: Retrieve at least two structurally related cases when useful, map relations and specify where analogy breaks.
Limit: No fixed number of examples guarantees LLM transfer; irrelevant analogies can anchor the answer.
Existing related knowledge: 00-core/research-first-decisions.md.

## EX-033 — R34 (EXTEND)

[National Academies, How People Learn II (2018)](https://www.nationalacademies.org/read/24783/chapter/5) — consensus synthesis. Reviewed: Integrating Types of Learning section.

Source observation: Remembering facts and transferring models benefit from different learning activities; contrasting instances can support transfer.
Transfer hypothesis: Evaluate unfamiliar variants and explain differing conditions instead of measuring source recall alone.
Limit: Human learning evidence; context injection is not training model weights.
Existing related knowledge: 05-evals.

## EX-034 — R34 (CHALLENGE)

[Macnamara, Hambrick & Oswald deliberate practice meta-analysis (2014)](https://pubmed.ncbi.nlm.nih.gov/24986855/) — meta-analysis. Reviewed: Abstract: domain differences in explained variance.

Source observation: Reported association between practice and performance differs substantially by domain (26% games, 21% music, 18% sports, 4% education, under 1% professions).
Transfer hypothesis: Do not equate accumulated agent cases or practice volume with expert competence; test performance on diverse unseen tasks.
Limit: Operational definition and study design matter; variance explained is not causal improvement; debate about deliberate practice not fully reviewed.
Existing related knowledge: 05-evals.

## EX-035 — R34 (EXTEND)

[Adaptive expertise in educational/workplace settings, overview of reviews (2023)](https://link.springer.com/article/10.1007/s10459-022-10190-y) — overview of reviews. Reviewed: Summary and discussion of inconsistent terminology.

Source observation: Adaptive performance responds to change; the literature lacks uniform definitions of adaptive expertise.
Transfer hypothesis: Separate routine task speed from appropriate adaptation when constraints change; document operational definitions.
Limit: Human expertise literature has construct/measurement heterogeneity; not a validated agent metric.
Existing related knowledge: 05-evals.

## EX-036 — R35 (CHALLENGE)

[Vaccaro, Almaatouq & Malone, Human-AI meta-analysis (2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11659167/) — preregistered systematic review/meta-analysis. Reviewed: Abstract, Results, synergy and augmentation, search period.

Source observation: 106 experiments, 370 effects: combined performance averaged lower than the better solo participant (g=-0.23, 95% CI -0.39 to -0.07), but better than humans alone (g=0.64, CI 0.53 to 0.74).
Transfer hypothesis: Compare team workflow against strongest feasible single baseline, not a weak one; separate decision and creative task strata.
Limit: Studies Jan 2020–Jun 2023; varied designs and possible publication bias; human-AI is not agent-agent.
Existing related knowledge: 05-evals.

## EX-037 — R35 (EXTEND)

[Bucinca, Malaya & Gajos, Cognitive forcing (2021)](https://arxiv.org/abs/2102.09692) — primary experiment. Reviewed: Abstract: N=199, forcing interventions and subjective ratings.

Source observation: Forcing interventions reduced overreliance versus simple explanations in studied tasks, with worse subjective ratings and heterogeneous benefits.
Transfer hypothesis: Require independent preliminary judgments for high-consequence review only when value justifies added friction.
Limit: Do not generalize human cognitive motivation to models; more deliberation not automatically better.
Existing related knowledge: 05-evals.

## EX-038 — R35 (CHALLENGE)

[Choi, Zhu & Li, Debate or Vote (NeurIPS 2025)](https://proceedings.neurips.cc/paper_files/paper/2025/hash/934252acd87f254d5d4672fbde283bd2-Abstract-Conference.html) — conference experiments and theory. Reviewed: Proceedings abstract: seven NLP benchmarks and martingale model.

Source observation: Most reported multi-agent debate gains came from voting; targeted correction improved debate under tested conditions.
Transfer hypothesis: Benchmark independent decisions, voting and evidence-based review against solo; avoid meetings without information gain.
Limit: Specific tasks/models and theory assumptions; correlated model errors can defeat majority voting.
Existing related knowledge: 05-evals.

## EX-039 — R35 (CHALLENGE)

[Huang et al., LLM self-correction (ICLR 2024)](https://proceedings.iclr.cc/paper_files/paper/2024/hash/8b4add8b0aa8749d80a34ca5d941c355-Abstract-Conference.html) — conference experiments. Reviewed: Proceedings abstract: intrinsic self-correction without external feedback.

Source observation: Models struggled to correct reasoning without external feedback and sometimes degraded.
Transfer hypothesis: Require new evidence, an executable oracle or explicit changed assumptions before calling a self-review verification.
Limit: Specific reasoning benchmarks and model generation; no universal prohibition on self-critique.
Existing related knowledge: 05-evals.

## EX-040 — R35 (CHALLENGE)

[When collaboration fails, Scientific Reports (2026-04-08)](https://www.nature.com/articles/s41598-026-42705-7) — primary experiments. Reviewed: Abstract, debate experiments, Limitations section.

Source observation: Persuasive adversarial agents can increase incorrect consensus in tested multi-agent configurations.
Transfer hypothesis: Keep provenance and evidence independent of persuasive consensus; preserve disagreement and adversarial test cases.
Limit: Authors note limited repetitions, model variants and parameter sweeps; not a measured risk rate for our team.
Existing related knowledge: 05-evals.

## EX-041 — R35 (EXTEND)

[Liu et al., Lost in the Middle (2024)](https://aclanthology.org/2024.tacl-1.9/) — primary experiments. Reviewed: Abstract: multi-document QA and key-value retrieval.

Source observation: Relevant context position affected performance in studied long-context models.
Transfer hypothesis: Retrieve bounded decision-relevant material and test whether the agent actually uses it.
Limit: Model-specific historical result; do not infer optimal token count or universal position effect.
Existing related knowledge: 00-core/adaptive-workflow-router.md.

## EX-042 — R35 (EXTEND)

[Doshi & Hauser, AI and creative diversity (2024)](https://pubmed.ncbi.nlm.nih.gov/38996021/) — primary experiment. Reviewed: Indexed abstract: short-story generation experiment.

Source observation: AI ideas improved individual judged creativity while reducing collective diversity in the studied writing task.
Transfer hypothesis: Evaluate variety across independent visual briefs, not just average individual quality; separate generation before examples when appropriate.
Limit: Story-writing study not proof of AI slop in websites; direct page open was blocked.
Existing related knowledge: 09-roadmap/visual-craft-integration-candidate.md.

## EX-043 — R38 (SUPPORT)

[Toyota Production System, Jidoka and Andon](https://global.toyota/en/company/plant-tours/production-system/) — first-party operational description. Reviewed: Jidoka / when an issue occurs.

Source observation: Production can stop at abnormality and workers can signal a leader through an Andon board.
Transfer hypothesis: Expose exceptional conditions and give appropriate authority to pause unsafe automated actions; avoid merely decorative alerts.
Limit: Manufacturer account, not controlled causal evidence or authorization to interrupt real systems.
Existing related knowledge: 00-core/risk-model.md.

## EX-044 — R38 (SCOPE)

[Haynes et al., surgical checklist (2009)](https://www.nejm.org/doi/abs/10.1056/NEJMsa0810119) — prospective before/after study. Reviewed: Methods and abstract, eight pilot hospitals.

Source observation: Introduction of checklist was associated with lower measured complications and mortality in eight participating hospitals.
Transfer hypothesis: Study whether a quality gate improves actual outcome instead of counting completion.
Limit: Nonrandomized before/after; confounding and site conditions may matter.
Existing related knowledge: 05-evals.

## EX-045 — R38 (CHALLENGE)

[Urbach et al., Ontario surgical checklists (2014)](https://pubmed.ncbi.nlm.nih.gov/24620866/) — observational pre/post evaluation. Reviewed: Abstract and adjusted outcomes.

Source observation: Ontario implementation was not associated with a statistically significant reduction in measured operative mortality or complications.
Transfer hypothesis: Record adoption fidelity and outcomes separately; a passed checklist is not proven improvement.
Limit: Different context and design from Haynes; nonsignificance is not proof of zero effect or universal failure.
Existing related knowledge: 05-evals.
