# Delivery endpoints

Use the requested endpoint and project's rules. A single task may move through several endpoints under separate authority. Record each decision in the [delivery record](../templates/delivery-record.md).

| Endpoint | Procedure | Done when |
| --- | --- | --- |
| Evidence only | Report findings, evidence and uncertainty. | The investigation question is answered to the available evidence. |
| Reviewed plan | Complete [feature planning](../tasks/feature-planning.md), present the visual artifact and record independent review and decisions. | The reviewed plan version is accessible, item readiness is recorded and unresolved choices are explicit. Honor a requested user confirmation checkpoint. |
| Direct integration | Confirm the target branch permits direct integration, authority covers all effects and required checks and acceptance pass. Integrate the verified candidate and confirm target revision and relevant behavior. | Target branch and post-integration checks are verified. |
| Open PR | Confirm permission, respect the project's PR template, push the candidate branch and open or update the PR against the agreed base. Include acceptance evidence. | The PR URL, head and base are verified and unresolved checks are disclosed. |
| Follow PR to mergeable | Own current-head checks and reviews, fix findings, rerun affected evidence and refresh reviews. Confirm required approvals, checks, base compatibility and merge eligibility at the latest head. | PR is ready to merge or a specific externally owned blocker is recorded with owner and wake condition. |
| Merge | Reconfirm authorization, latest head, required gates and any automatic release effect before merging. Verify the resulting target revision and affected behavior. | Merge and required post-merge checks are verified. |
| Deploy | Verify authority for the environment and revision, release gates and relevant recovery plan. Deploy and check artifact identity and behavior at the affected entry point. | Deployed revision and behavior are verified, or a failure and authorized recovery are recorded. |

Use a PR when requested or required by project rules. A low-risk repo may permit direct integration. An open or mergeable PR does not grant merge or deployment authority.
