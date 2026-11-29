# Requirement discovery and planning

Use for every new feature, including requests that arrive as a rough idea. Survey, Refine, plan Review, implementation and acceptance form one delivery lifecycle. Small requests can use a short survey and one item. Broader requests need deeper evidence and dependent items. Reuse reviewed work that still holds against the current system.

## Survey

Retain the original prompt, references, constraints and later decisions in the delivery record. Identify the desired user outcome and inspect the current system, existing capabilities, adjacent flows and prior issues before proposing changes. Record the source revision or environment for findings. Distinguish observations, inferences and unknowns.

Use multiple agents to research complementary questions in parallel. Give every researcher the original prompt and relevant constraints, plus a distinct question such as user flows, architecture and reuse, or integration risks and verification. Request source or runtime evidence, alternatives and open questions. Size the assignments to the uncertainty. In Orca follow its orchestration skill. Elsewhere use the available agent mechanism. If multiple agents are unavailable, perform the research locally, disclose that limit and retain the independent review as pending until it can be performed.

The coordinator reconciles conflicting findings against evidence and checks the combined findings against the original request. Keep essential complexity and constraints visible in the handoff.

## Refine

Create one integrated plan using the [visual plan contract](../plan-presentation.md). Explain the problem, proposed change, options and recommendation in plain language. Resolve questions from available evidence before asking the user for a product decision. Record remaining assumptions and their implications.

Split the proposed outcome into independently verifiable items. Use the existing tracker when available, or stable IDs in the plan and delivery record. Each item carries its user outcome, scope and explicit boundaries, dependencies, affected entry points, stable acceptance criteria and proposed verification. Give exclusions a reason grounded in the request or a recorded decision.

An item is ready when its scope and observable acceptance criteria are clear, prerequisites for starting it are available, behavior-affecting decisions are resolved and plan review findings affecting it are settled. Show unresolved items as pending. Link dependent items and distinguish prerequisites for starting work from prerequisites needed later for acceptance.

## Independent plan Review

Assign a reviewer who did not author the plan. Supply the original prompt and subsequent decisions, research evidence, exact plan version, proposed items and relevant project rules. Let the reviewer form their own conclusions.

Require review of factual claims, coverage of the original need, adjacent system effects, reuse, scope coherence, dependencies, failure and recovery flows, and whether acceptance criteria can be exercised. Also review the plan's clarity and visual explanations. Record substantiated findings and evidence. Fix the plan and affected items, then obtain re-review of material revisions. Record the version reviewed and disposition of findings.

Resolve major product choices with the user. If the user requested a planning checkpoint, wait for their confirmation before implementation. Otherwise proceed with ready items under the existing request and authority. Planning-only work ends with the reviewed plan, items and outstanding decisions.

## Implementation and acceptance

Give the implementer the original request, reviewed plan version and ready item with the [worker brief](../templates/worker-brief.md). Follow the selected implementation playbook and delivery endpoint. Review code and independently accept the frozen candidate through actual entry points using the [core rules](../core.md). Map each result back to its item and criterion.

Implementation failures return to implementation and re-verification. A changed requirement, invalid assumption or scope change returns to Survey or Refine as needed, updates the plan and items, and receives review of the affected changes. Preserve prior decisions and explain evidence carried forward. Close an item after its criteria pass and its authorized endpoint is verified. Report partial completion when other required items remain open.
