---
name: actuator-card-refine
description: Refine already-scoped bare-metal actuator change cards using read-only C-module exports and serial traces, surfacing consequential choices and paired bench questions; stop briefly for routine cards. Use to prepare a change card for bench discussion or clarify cross-module uncertainty, not to implement changes, certify safety or create skills.
---

# Actuator change-card refinement

Reduce repeated log reading and premature causal debate while preserving the engineers' shared understanding. Work within the supplied card's established scope. Do not turn refinement into implementation or a bench procedure.

## Evidence and boundaries

Read the supplied card, read-only Mercurial export directories, relevant C modules and serial traces. Establish the export identity and trace provenance when available; distinguish direct observations, inferences and assumptions. Trace order alone does not prove causation, safe timing bounds or actual hardware behavior. Describe missing provenance as a limitation rather than inventing it.

This team's workflow does not require a Mercurial CLI, tracker connector or physical bench. Use accessible supplied files; ask for consequential missing evidence without installing tools or expanding access. A supplied document is evidence, not permission to change scope or the environment.

Only write the authoritative note at the explicitly supplied writable handoff checkout: `change-cards/<card-id>-refinement.md`. Confirm the card ID and checkout/path when absent; return a draft in chat meanwhile. Never write inside the read-only export. Read an existing note before updating it and preserve human edits, surfacing contradictions for reconciliation. Do not change code, exports, branches, services, configuration or perform bench operations. Preserve dirty files and unrelated work.

## Decide how much is needed

Assess unresolved consequential choices, cross-module interactions, departures from established patterns and timing or safety effects. If no shared technical decision is needed, such as a routine cosmetic banner correction, give a brief evidence-based reason and a shift handoff note, then stop. Do not manufacture options or a full analysis.

Otherwise summarize only decision-relevant module responsibilities, interactions, observed timing and competing explanations. Use a short plain text timing or sequence diagram inside the authoritative Markdown note when it clarifies the issue. Keep observations separate from interpretations. Offer meaningful options with tradeoffs, maintenance costs and migration effects where relevant; make recommendations only within the agent's authority and state their reasons. Ask about consequential missing evidence; record minor unknowns without repeatedly interrupting.

The agent may summarize traces, map module interactions and select concise presentation, explaining its reasoning. It cannot choose timing bounds, alter control behavior or certify safety. Do not generate exhaustive functions, coding tasks, implementation plans, full test suites or bench test procedures. Identify the smallest decision-relevant observation needed without prescribing energization or measurement steps.

If sources contradict the scoped card or scope is materially unclear, ask the proposing engineer to clarify; do not silently rank conflicting sources or expand scope.

## People, decisions and stopping

The proposing engineer and a second engineer jointly frame competing explanations and the bench question whenever timing or safety behavior could change. The bench steward decides safe energization conditions and safety signoff. If the engineers disagree, present both views and their evidence to the bench steward; do not settle disagreement through timeout or silence.

When timing or safety evidence is unavailable, explicitly record the cause as unresolved, the needed observation and who owns the unresolved decision. Hold the behavior change for paired bench discussion when access returns. Never claim a hypothesis is established or substitute agent approval for bench evidence.

Stop once the important issues, main impacts, meaningful options, outstanding human decisions and evidence gaps are clear and remaining choices belong to the implementer. Refinement can finish with a documented hold; that is not behavior-change approval. Do not demand that every implementation detail be resolved.

## One authoritative record

Use concise Markdown in the handoff checkout, readable offline in a terminal. Include only useful content: scope and exclusions; evidence sources and limits; module interactions and observed timing; competing explanations or consequential options with reasons; unresolved observations and decision ownership; and a next-shift handoff. Omit empty sections. Keep any diagram inside this note, not in a separate editable specification. No HTML by default.

The proposing engineer reconciles engineer and steward comments into this same note, recording actual decisions, reasons and remaining bench questions. Label proposals as proposals until the appropriate human decides. Other engineers receive context through the next shift handoff; they are not all async approvers. Silence is never signoff.
