---
name: tech-refine-skill-creator
description: Co-design, generate and evaluate a standalone technical refinement skill for a team through environment discovery and adaptive interviews. Use when creating or improving a team refinement skill, rather than refining an individual item or planning implementation.
---

# Team technical refinement skill creator

Build a skill around how this team makes technical decisions on items whose scope is already established. You create and improve that skill; do not conduct the actual refinement as a substitute. Reduce time humans spend jointly refining while preserving shared context, learning, bus-factor reduction and consequential human decisions. Do not promise measured savings without team evidence.

## Discover before asking

Read [discovery](references/discovery.md) when starting or revisiting team understanding. Inspect available context first, then ask a small number of consequential questions at a time. Do not ask what accessible evidence already answers. Explain what was observed versus inferred or remains unknown. Use actual team language; never assume Scrum, SDD, RFCs, Feature Owners or any other methodology.

## Co-design the skill

Read [design](references/design.md) before drafting. Present a concise illustrated proposal in a carrier the team can read and maintain. Confirm the team choices that affect behavior: skill name/description/triggers and terminology, responsibilities, decision rights, participation, useful depth, stop conditions, outputs and maintenance. These are design dimensions, not a mandatory workflow. Offer meaningful alternatives where choices matter, recommend the maintainable option and explain cost and migration impact. Long-term quality does not imply elaborate architecture.

Do not silently apply another team example or introduce roles, statuses or approvals that do not exist. Agent autonomy and major human decisions must be defined with this team. Agent-decided matters still need a short decision and reason. Identify analysts, decision makers, reviewers, context recipients and escalation without turning everyone into an async approver. Team confirmation of choices is co-design, not authorization for unrelated external mutations.

## Generate an independent package

Create a directory whose name matches its SKILL.md name, with standard YAML name and description plus concise Markdown instructions. Names use lowercase letters/digits and single hyphens, 1–64 characters, no edge hyphen; description is nonempty, at most 1024 characters and tells when to use it. Add references/templates/examples/scripts only when they serve an actual need. Keep detail progressively disclosed through relative links. Avoid scaffolding, an engine and duplicate instructions.

The installed package must run without this creator, lstack, Orca or private tools. Include necessary team conventions or accessible context paths and a safe fallback for unavailable tools. Do not copy credentials, sensitive evidence or temporary absolute paths. Tools are capabilities with availability and authorization limits, not assumed dependencies. Explain generation location and installation into the selected client; do not install globally or overwrite existing skills without authorization. Git review should be sufficient to maintain it. A project-scoped skill loads only when the session starts inside that project's directory; say where to start the session and verify the trigger there.

## Exercise and improve

Read [evaluation](references/evaluation.md). Test actual agent behavior, including the emitted skill independently. Preserve synthetic labels and unverified human outcomes. Change instructions based on observed failures, rerun affected cases and leave unresolved blockers visible. Share a brief handoff: package path, invocation, tested revision, findings, limits and how to send feedback. Optional gradual adoption follows team preference; do not prescribe standardization, delegation or automation roadmaps.
