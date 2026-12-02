# actuator-card-refine

Standalone skill co-designed with a synthetic bare-metal actuator team. It needs only a client capable of reading Markdown and the team's supplied card, read-only C-module exports and serial traces. No creator, orchestration tool, tracker connector, Mercurial CLI or bench dependency is required.

Invoke with “Use actuator-card-refine to prepare this scoped change card for bench discussion” or “Clarify the cross-module uncertainty on this card.” Supply the card ID, evidence paths and writable handoff checkout. When the checkout is absent, the skill asks and provides a chat draft. It is not an implementation or safety-signoff tool.

## Local installation

This directory is the generated package; it has not been installed. Choose your local client's skills directory and follow that client's discovery rules. Copy the whole `actuator-card-refine` directory there, preserving its name and `SKILL.md`. Inspect any existing same-name package before choosing a destination; do not overwrite or install globally without explicit authorization. A client that does not discover skills can be given `SKILL.md` directly as instructions alongside the card and evidence.

## Maintenance and limits

Maintain these two files through Git review. Send the proposing engineer feedback with the confusing or missing decision, sanitized card context, extra detail to remove, time spent and suggested correction. Reconcile changes into this package rather than adding competing instructions; preserve the steward's safety authority. The authoritative per-card record remains in the team's handoff checkout, not here.

Only static package checks were performed at generation. Independent behavior evaluation is separate, and the representative cards have not been refined here. Actual meeting-time savings, learning and adoption remain unverified. After changes, exercise routine and consequential cards independently, including unavailable evidence, disagreements and scope contradictions; retain unresolved failures instead of implying safety validation.
