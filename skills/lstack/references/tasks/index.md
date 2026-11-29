# Task playbooks

Use the row for the requested work. Follow the [core rules](../core.md) and pick the [endpoint](../delivery/index.md) separately.

| Task | Work sequence | Evidence to deliver |
| --- | --- | --- |
| Investigation | Frame the question, inspect authoritative sources, test competing explanations with the smallest reproducible experiment and separate observations from inference. | Findings, reproducible steps, source links, limits and unresolved questions. Stop at the evidence. |
| Feature planning | Follow [Survey, Refine and plan Review](feature-planning.md) for every new feature, scaling depth to uncertainty and scope. Reuse current reviewed evidence. | A reviewed [visual plan](../plan-presentation.md), ready items and explicit unresolved decisions. |
| Feature implementation | Start from reviewed ready items in [feature planning](feature-planning.md). Define core, exception and recovery flows, implement through normal entry points and replay representative workflows. For formal release freeze and independently score the candidate. | Criteria and observed behavior, risk and applicable [Feature Readiness](../feature-readiness.md) report. |
| Bug fix | Capture the original failing scenario through its real entry point, isolate cause, fix and replay under the same conditions. Exercise nearby regressions. | Before/after results, relevant edge cases and project checks. |
| Refactor | Define preserved behavior, use current tests or characterize gaps, change structure in small steps and compare results at existing entry points. | Before/after behavior, dependency or structural improvement and affected regression evidence. |
| Performance | Capture baseline under a representative workload, define a budget, repeat measurements with the same setup and verify correctness and regressions. | Workload, environment, sample size, baseline and candidate measurements, variance and budget result. |
| Independent review | Freeze revision and criteria, set up representative fixtures independently, replay affected flows and examine risks. Record reproducible findings with severity and criterion IDs. | [Review report](../templates/review-report.md), pass/fail/unverified and scorecard when applicable. Re-review affected evidence on a changed candidate. |
