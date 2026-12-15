# Visual craft integration — proposal, not active policy

Status: CANDIDATE / NOT ACTIVATED, 2026-12-15. The historical corpus cutoff remains 2026-09-30. This is an operational integration proposal; it does not change the frozen ledger, stage maturity, skill package behavior, risk policy, or release gates.

## Fit with existing method

Use the existing research-first route and UI Brain crosswalk for stages 7–11; Stage 12+ receives implementation and system contracts. Do not invent a separate methodology, duplicate specialist evidence, or give a design tool authority over domain invariants, project facts or deployment.

For an approved UX/UI change, the candidate handoff would record:
- Context of use, user task, product constraints, existing design system and baseline.
- Existing design vs alternative direction, with evidence and project-specific reasons. Aesthetic choices are contextual, not a universal ban list.
- A bounded UI decision record linking structure, type, density, interaction and motion to task needs; representative reference sources and exact versions.
- Acceptance examples and runtime oracles: loading, empty, error, permission, recovery, keyboard, viewport, state/URL restoration where relevant; separate visual critique from functional/architecture verification.
- Existing gates and closure capture the outcome, limitations and ownership. No new gate for unrelated low-risk changes.

## Candidate sources (public examples, not promoted evidence)

- https://github.com/pbakaus/impeccable/tree/0e59f0d53ab23f4ae26b6ff80d42c0ca6ec5efca
- https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design
- https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97

Record compatibility, license and execution policy before loading an external asset. Read-only inspection is not installation.

## Activation conditions

1. Specialist owner reviews and scopes evidence; competing rules and counterexamples preserved.
2. Run a frozen comparative benchmark with same task, model and budget across arms; independent rubric review; record failures, not just averages.
3. Verify in a bounded real product pilot with safe fixtures and baseline/after comparison. Resolve changed oracle vs product failure explicitly.
4. Owner accepts the change; route into the existing stage playbook and optional adapter, updating standalone skill copies and relevant evals as needed. Run existing validators. Otherwise keep proposal inactive.
