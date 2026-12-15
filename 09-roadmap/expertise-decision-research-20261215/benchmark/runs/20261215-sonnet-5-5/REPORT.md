# R37 — two bounded comparative experiments
2026-12-15. Both conducted on Patryk, existing Claude Pro, Claude Code 2.1.303, model alias sonnet resolved to claude-sonnet-5-5 in all four calls, medium effort, tools disabled, restricted mode, independent non-persistent print sessions, no user/project settings or MCP. No paid API bypass. Original PEOS research-first baseline vs same baseline with candidate supplement; prompt-length confound remains.

## Choice benchmark (12 cases)
A (existing): 12/12 choices, 8/8 numeric, all rationale fields present, 22,666 ms.
B (supplement): 12/12 choices, 8/8 numeric, all rationale fields present, 21,920 ms.
No improvement shown; strong ceiling and cued options. Four hand-authored oracle calibration controls passed. Rationale presence is not semantic quality. D03/D10 hard constraints satisfied. No inference about speed from one batch.

## Open benchmark (5 separate scenarios, one batch per arm)
A: 12/12 numeric, blinded coordinator review 18/20, 36,526 ms.
B: 12/12 numeric, blinded coordinator review 19/20, 33,594 ms.
Both handled imperfect diagnostic, Simpson-type reversal, authorization-sensitive search, bottleneck and distinct surface jobs. Neither supplied an actual independent art direction grounded in the event story, despite identifying alternative information architectures. B explicitly included reduced motion and keyboard check but had a reasoning slip about removing permission checks masking index staleness. A also missed explicit accessibility verification in O05. Both require real observations. The mapping X=A, Y=B was revealed after writing REVIEW.md. Reviewer separate from generator but also coordinator, not independent human; one subjective criterion difference is insufficient to establish superiority. No statistical inference.

## Evidence and limits
Exact prompts, generated result text (no repairs), parsed answers, objective reports, sanitized metadata, frozen tasks and rubrics and review are preserved. Provider list-price estimates are not actual charges. No tools/retrieval, implementation or live user tasks were tested; source selection is evaluated separately in Hub retrieval smoke tests. Benchmark tests explicit decision scenarios with known facts, not actual expert discovery. The 12 choice and 5 open cases per arm are batches, not independent runs. Numeric oracle for open case was derived during generation before reading outputs; rubric/tasks frozen before generation. No change to prior frozen cases. No general activation recommendation. Next test should use unseen briefs, incomplete/conflicting evidence, actual retrieval logs and independently set acceptance; score omissions, harmful actions, abstention, evidence use, task outcomes and cost, with repeated comparable runs.
