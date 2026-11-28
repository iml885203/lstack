# Feature Readiness

Apply this scorecard to formal feature releases. Independent reviewers score the frozen candidate and attach reproducible evidence. Agree ownership when more than one reviewer contributes and resolve conflicting findings by replay. Rate each dimension from 1 to 5 with equal weight. Use 2 or 4 for evidence between anchors.

| Dimension | 1 | 3 | 5 |
| --- | --- | --- | --- |
| Value | User problem unclear | Solves a clear problem | Evidence shows meaningful user benefit |
| Usability | Difficult to complete independently | Core operation can be completed independently | First-time use, feedback and recovery are intuitive |
| Completeness | Core scenarios missing | Main scenarios covered | Important exceptions and recovery handled |
| Consistency | Conflicts with product behavior or design | Follows existing conventions | Interaction, language and feedback are coherent |
| Simplicity | Substantial unnecessary steps or complexity | Complexity is proportionate | Each step and element serves a user need |
| Reliability | Material quality defects | Meets required performance, safety and stability | Verification covers important failures |

Apply in order.

1. **Blocked** if a hard gate fails. Hard gates cover security or permission defects, data correctness, usability of core flows and necessary performance or stability.
2. **Blocked** if an evidenced score is below 3.
3. **Pending verification** if necessary evidence is missing.
4. **Improve and re-score** if all scores are at least 3 and the unrounded mean is below 4.
5. **Ready for release** if all scores are at least 3, the unrounded mean is at least 4 and hard gates pass.

Record revision, scope, one score and linked evidence per dimension, hard gates, outcome and improvements. The [core rules](core.md) also require passing acceptance criteria, applicable project gates and separate release authority.
