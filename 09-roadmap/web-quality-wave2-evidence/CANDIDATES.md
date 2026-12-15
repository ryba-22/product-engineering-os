# Wave 2 — candidate knowledge

Generated reading view of candidates.jsonl and source-register.jsonl. Every item is CANDIDATE, not adopted policy. Existing related IDs are semantic neighbors, not automatic equivalence.

## W2-2001 — R20 (EXTEND)

Design Engineering Skill separates project inspection, scoped guidance selection and rendered verification.

Source: [DE](https://github.com/ryktara/design-engineering-skill/blob/e2ef38763116bb839c8da4b724fc15531d16c0b6/design-engineering/SKILL.md) — Steps 2,3,7. Evidence: agent_instruction; source_stated.
Scope: Agent-guided UI change.
Limit: Instruction is not proof of invocation or usefulness.
Verification: Benchmark routing and rendered output independently.
Existing related knowledge: 09-roadmap/visual-craft-integration-candidate.md.

## W2-2002 — R20 (EXTEND)

The skill exposes requirements validation, guidance retrieval and direction as separate CLI operations; direction can write a fingerprinted artifact.

Source: [DECODE](https://github.com/ryktara/design-engineering-skill/blob/e2ef38763116bb839c8da4b724fc15531d16c0b6/design-engineering/scripts/advise.py) — main commands requirements/classify/search/guidance/direction. Evidence: static_code; static_code_observation.
Scope: Read-only static skill audit.
Limit: No execution, dependency/security or correctness guarantee from this file.
Verification: Review all executable paths and test in isolated environment before activation.
Existing related knowledge: 00-core/routing.md.

## W2-2003 — R20 (CHALLENGE)

Author reports held-out 5/11 thresholds met and critical recall about 0.45 vs 0.80 target; even precision-focused retrieval can omit vital concepts.

Source: [DERES](https://github.com/ryktara/design-engineering-skill/blob/e2ef38763116bb839c8da4b724fc15531d16c0b6/research/PHASE6-RESULTS.md) — Sections A, O–P, S–V. Evidence: author_evaluation; source_stated.
Scope: Candidate c4, authors' own test distribution.
Limit: No independent replication; personal-ready label is not stable-candidate qualification.
Verification: Use frozen unseen briefs; evaluate critical recall and harmful guidance separately.
Existing related knowledge: 05-evals;09-roadmap/visual-craft-integration-candidate.md.

## W2-2004 — R20 (SUPPORT)

Freeze acceptance thresholds and preserve failed results rather than adjusting them after benchmark exposure.

Source: [DETH](https://github.com/ryktara/design-engineering-skill/blob/e2ef38763116bb839c8da4b724fc15531d16c0b6/design-engineering/evals/heldout-v5/THRESHOLDS.md) — Threshold policy referenced by Phase 6. Evidence: author_evaluation; analyst_inference.
Scope: Agent evaluation.
Limit: A genuinely wrong oracle can be corrected in a new version while retaining historical result.
Verification: Hash protocol before execution and compare all revisions.
Existing related knowledge: 05-evals;01-governance/source-delta-pipeline.md.

## W2-2005 — R20 (SCOPE)

Treat animation guidance as conditional on frequency, purpose, interruption and runtime rather than a universal list of allowed properties.

Source: [EMIL](https://github.com/vercel-labs/open-agents/blob/71cac9f3874b3fcd0082a3f3db7ce63db87feafd/.agents/skills/emil-design-eng/SKILL.md) — Animation framework / performance headings. Evidence: agent_instruction; analyst_inference.
Scope: Motion design guidance.
Limit: Transform/opacity preference is heuristic; layout animation can be valid.
Verification: Inspect traces and test reduced-motion and cancellation paths.
Existing related knowledge: 09-roadmap/visual-craft-integration-candidate.md.

## W2-2006 — R20 (SUPPORT)

A skill format supports staged loading of description, instructions and resources; host must actually perform retrieval.

Source: [AGENTSPEC](https://github.com/agentskills/agentskills/blob/main/docs/specification.mdx) — Progressive disclosure. Evidence: format_specification; source_stated.
Scope: Agent integration.
Limit: Format compliance does not establish activation or adherence.
Verification: Log source retrieval and instruction use against held-out tasks.
Existing related knowledge: 00-core/routing.md.

## W2-2007 — R20 (SCOPE)

A small always-visible index outperformed on-demand skill retrieval in reported Next.js tasks; activation failure is a separate failure class.

Source: [VEREVAL](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals) — Vendor Next.js evaluation. Evidence: observational_case_study; source_stated.
Scope: Framework-specific benchmark.
Limit: Cannot infer general superiority for design or other agents; already considered in first wave.
Verification: Compare always-on index and scoped specialist under same host/model/task.
Existing related knowledge: 09-roadmap/visual-craft-integration-candidate.md.

## W2-2008 — R20 (EXTEND)

Separate hidden acceptance tests from agent inputs and pin evaluator identity; transcript absence should be an infrastructure failure, not proof of non-use.

Source: [VE](https://github.com/vercel-labs/agent-eval/blob/36abe948667d65c3f0143b56dc91583bf665073a/README.md) — Hidden helpers, transcript assertions, fixed judge. Evidence: tool_documentation; source_stated.
Scope: Agent evaluation harness.
Limit: Default self-grading may be biased; external gateway costs/access not authorized.
Verification: Inspect evaluator isolation and compare traces with expected retrieval events.
Existing related knowledge: 05-evals.

## W2-2101 — R21 (EXTEND)

FigmaEval fixes requirements/resources while allowing open visual solutions, checks deliverable viability, then evaluates rendered and structural quality with designer comparisons.

Source: [FIG](https://github.com/PCNNgyy/figmaeval/blob/091a0f8814bd40612369f4ada1eb9d97e87ac4b2/README.md) — Pipeline and Evaluation Protocol. Evidence: author_evaluation; source_stated.
Scope: Native design artifact tasks.
Limit: Not a functional web or backend benchmark; author-reported results, not replicated.
Verification: Use equal brief/assets, required-state completeness gate and blinded human comparisons.
Existing related knowledge: 05-evals;09-roadmap/visual-craft-integration-candidate.md.

## W2-2102 — R21 (SCOPE)

Do not score structural properties absent from the observed evidence; FigmaEval notes compact summaries cannot independently score Auto Layout.

Source: [FIGR](https://github.com/PCNNgyy/figmaeval/blob/091a0f8814bd40612369f4ada1eb9d97e87ac4b2/benchmark/benchmarks/rubrics/fixed-v4.json) — Fixed-v4 artifact; README evidence boundaries. Evidence: author_evaluation; analyst_inference.
Scope: Visual and structural evaluation.
Limit: Rubric thresholds for Figma do not automatically apply to DOM or backend.
Verification: Bind each criterion to screenshot, layer tree, runtime or architectural oracle.
Existing related knowledge: 05-evals.

## W2-2103 — R21 (EXTEND)

Vision2Web covers static, interactive multi-page and full-stack tasks using GUI workflows plus visual judging.

Source: [VISION](https://proceedings.mlr.press/v306/he26n.html) — Proceedings abstract. Evidence: primary_empirical_research; source_stated.
Scope: Agent coding evaluation.
Limit: Benchmark task distributions and verifier failure modes limit generalization; not run here.
Verification: Stratify benchmark by capability; report visual and functional scores separately.
Existing related knowledge: 05-evals.

## W2-2104 — R21 (EXTEND)

Component-level localization and behavior probes distinguish visible controls from working controls; authors report behavior frequently trails localization.

Source: [VISTA](https://arxiv.org/abs/2605.26144v4) — v4 abstract. Evidence: primary_empirical_research; source_stated.
Scope: Design-to-app benchmark.
Limit: Published preprint claims not independently reproduced; fixtures differ from our products.
Verification: Map required controls to executable behaviors and record failed/never-exercised checks.
Existing related knowledge: 05-evals.

## W2-2105 — R21 (EXTEND)

Evaluate frontend, backend and database functionality separately rather than accepting attractive mock data as full-stack evidence.

Source: [FULL](https://arxiv.org/abs/2602.03798) — Abstract: FullStack-Bench. Evidence: primary_empirical_research; source_stated.
Scope: End-to-end agent delivery.
Limit: Synthetic benchmark success does not establish production guarantees.
Verification: Assert authoritative data, permissions, retry and UI state at appropriate layers.
Existing related knowledge: 05-evals.
