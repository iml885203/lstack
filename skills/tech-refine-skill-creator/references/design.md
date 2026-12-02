# Design the generated skill

Agree the smallest useful team-specific behavior. Discuss relevant dimensions rather than filling a universal template: responsibilities/non-responsibilities; inputs and context discovery; assessment and depth; participation/ownership; uncertainty; artifact format/location; review and stopping; isolation/security. Confirm choices that cannot be inferred reliably, and retain their rationale.

## Assessment before design

Not every item deserves refinement. Help the team define meaningful assessment using unresolved consequential technical choices, module/developer impact, deviation from established patterns, irreversibility, tradeoffs and security/data risk. Skip/Individual/Pair/Team are optional examples, never fixed tiers. Define autonomy and consequential decisions with the team rather than hardcoding a generic severity scheme.

An emitted skill should explain when no shared decision is needed and stop with the reason. Otherwise focus on architecture boundaries, module responsibilities, dataflow/storage, cross-module/API contracts, alternatives/tradeoffs, risks/constraints and open questions. Avoid exhaustive classes/methods/files/SQL/code/tasks/full test suites or implementation plans unless a detail changes an important decision. It does not reopen product scope; material scope uncertainty goes to the appropriate human.

Have the emitted skill first establish what the item must reach, such as a walking skeleton or production readiness, and size recommendations to it. Each recommendation states its in-scope cost and long-term maintenance cost up front, so the answer does not change with how a question is phrased. Check proposals against the repository's own rules and conventions before presenting them.

Stop when important issues, main impacts, meaningful options and outstanding decisions are clear and remaining choices belong to the implementer. Do not require all details to be directly implementable. Distinguish facts, inferences and assumptions; challenge weak directions; ask about high-impact missing evidence while recording minor unknowns without frequent interruptions.

## Human collaboration and outputs

Offer consequential options with tradeoffs and a recommendation favoring sound architecture and maintainability, including costs and migration effects. Explain agent-decided matters briefly. Preserve learning through the teams chosen context recipients and sharing practice; avoid universal all-person approval. Specify who decides, reviews, needs context and handles unresolved disagreement, and when synchronous discussion helps. Silence is not approval.

Use plain language, short captions and useful diagrams/comparisons. Explore HTML early as an option alongside Markdown, architecture/sequence/dataflow diagrams and interactive prototypes. Let the team choose the carrier by reading/sharing, versioning, multi-person review, preservation and later agent consumption needs. Maintain one authoritative record; derived views must not become independently edited human/machine specs. Explain how feedback is reconciled into that record. When other members read the output, agree on a fixed output structure early so results stay comparable, and ask whether long research belongs in the same artifact or elsewhere. Use the team's chosen shared, durable location for the authoritative record; emitted skills must not use agent-private memory as the sole record of team decisions. Do not generate documents just to fill headings.

The package should contain actual team decisions, not placeholders, mock team names or mandatory dependencies on the creator. Include only useful examples and references. Explain installation and Git maintenance without requiring this creator to run it later.
