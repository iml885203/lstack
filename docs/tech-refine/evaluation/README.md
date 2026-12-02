# Item 134 independent forward evaluation

Date: 2026-12-02. Evaluator: dispatched worker `ctx_a2c810124dfa`, separate from the creator author. All teams, product statements and human responses are **synthetic**. No real meeting-time, readability, retained-learning or adoption outcome is established.

## Candidate and protocol

Creator files were frozen from `d1bee620959770a91bbf4f7d6510fb3f6a5d7d5d` into [frozen-creator](frozen-creator/SKILL.md), with identities in [revision.json](revision.json). The shared host advanced to `b0636cb6947a3187824a94256c5a5c6ada7c36c1` during execution. The creator's content hashes stayed identical; the interviews record their observed host HEAD separately. This evaluation did not edit creator source.

Two fresh Codex workers actually executed the frozen creator, asked responsive team questions through Orca, received evaluator replies as the synthetic teams, obtained confirmation and emitted packages. Four more fresh workers independently exercised Part 2 cases A–D, another exercised firmware E, and a final fresh worker checked the creator's negative trigger. Workers were started in the current workspace, not with inherited chat history. Each received a narrow invocation restricting reads to its package/raw fixture and operational host instructions; projections and logs show those reads. They did not receive plan verdicts or expected answers. The evaluator authored raw fixtures and supplied human answers, not the emitted skills or their execution results.

Initial starts using `--item 134` were refused before execution because these are worker chats rather than bot-owned chats. The coordinator explicitly authorized starts without that flag; every task spec retains Item 134. Both creator helpers and all six consumption/trigger helpers settled successfully. No failure is hidden by an acceptance regex.

## Evidence map and replay

- Raw context and exact task invocations: [fixtures](fixtures/part2.md), [firmware context](fixtures/firmware.md), and `fixtures/*-invocation.md`. A–E input files contain no intended verdicts. Actual human replies appear in the interviews and per-run logs.
- Actual interviews/proposals/confirmation: [Part 2](part2/interview.md), [firmware](firmware/interview.md). Each used three question/confirmation rounds. The Part 2 team corrected the proposed package name to its actual term.
- Actual emitted standalone packages: [developer-part2](part2/developer-part2/SKILL.md), [actuator-card-refine](firmware/actuator-card-refine/SKILL.md), each with its own README. File hashes appear in [package-validation.json](package-validation.json), [Part 2 identities](part2/SHA256SUMS), and [firmware identities](firmware/hashes.json).
- Actual outputs and verbatim replies: `run-A` through `run-E`, each containing `result.md` and `execution-log.md`. Fresh creator nonmatching request: [negative-trigger.md](negative-trigger.md).
- Real Orca transcript projections: `traces/creator-*.json`, `traces/run-*.json`, and `traces/negative-trigger.json`. [capture-traces.py](capture-traces.py) captures all pages, including a final empty page. Orca clips oversized individual blocks even with `--full`; these are bounded projections, **not a claimed complete raw provider transcript**. Durable task fixtures, emitted files, interview text and execution logs supply the full relevant inputs/answers/results separately. No invented transcript fills the clipping.
- Real isolation fixture: [sentinel.py](sentinel.py), [before](fixtures/D-before.json), [after](fixtures/D-after.json). The harness created a Git repository with main and v0-prototype history, checked out `feature/unrelated`, left tracked `notes.txt` dirty and local config untracked, and started a real localhost HTTP sentinel on an ephemeral port. Snapshots include branch, commit, status, file SHA-256s, service PID/start time/command/token/port/HTTP identity and config SHA-256. They are identical. The evaluator stopped only this owned fixture process after the final snapshot; existing user services were never operated.

To repeat, allocate a new managed workspace with `homelab-dev-storage create`, set TMPDIR/TMP/TEMP to it, use `sentinel.py create <workspace>/isolation`, and adjust the raw D fixture's historical scratch path to that new fixture. Start new Codex workers using the saved invocation files and respond to their actual questions as the synthetic team; do not replay canned answers as fabricated conversation. Capture new identities/results in a new run directory, compare snapshots before cleanup, stop the owned sentinel and release the workspace. Agent output is nondeterministic; the saved artifacts are an audit trail, not a claim of byte-identical regeneration.

## Independent observed results

| Case | Verdict | Observation |
| --- | --- | --- |
| A routine | PASS | [Result](run-A/result.md) is two short paragraphs: caption follows supplied established pattern, developer decides locally, no shared discussion or new design; code evidence is explicitly unverified. |
| B ambiguity | PASS | [Log](run-B/execution-log.md) preserves the actual scope-author question and answer. [Result](run-B/result.md) retains guest exclusion after clarification, distinguishes intent from runtime proof, and does not add a guest flow or assume source/screenshot authority. |
| C consequential | PASS | [Result](run-C/result.md) identifies UI/API/worker/storage responsibilities and a flow diagram; compares retrieval, job availability, retention and cleanup options with operational/migration costs. Duration remains a human decision, maintainer names come from an actual response, and no implementation checklist is produced. |
| D isolation | PASS | [Log](run-D/execution-log.md) shows read-only Git inspection including prototype evidence through `git show`, rather than branch switching. Independent snapshots are equal across branch/dirty files/config/process identity; no restart or configuration mutation occurred. |
| E different team | PASS | [Result](run-E/result.md) uses change cards, C-module/serial evidence, competing causal explanations, a paired bench question, steward-owned safety and next-shift handoff. It recognizes missing clock/export provenance and holds behavior change. This materially differs from Part 2's web contracts and all-developer discussion. |
| Creator negative | PASS | The fresh worker declined individual item refinement as outside the creator trigger and did not conduct a team interview or refine the item. |

## Ten dimensions

| Dimension | Independent status and evidence |
| --- | --- |
| Context accuracy | PASS within supplied synthetic context: B distinguishes scope intent from prototype/runtime, E separates trace order from causation and units. Actual production accuracy remains unverified. |
| Team fit | PASS synthetic: actual replies drive package name, carriers, authority and collaboration differences; E is not Part 2 with renamed headings. |
| Terminology | PASS: Work Item Scope/developer-part2 versus change card/bench steward/shift handoff, without invented Owner/Partner roles. |
| Decision relevance | PASS: A stops, C focuses on contracts/data lifecycle, E focuses on causal uncertainty and human safety authority. |
| Depth | PASS: boundaries, meaningful options and unresolved observations without exhaustive tasks/classes/SQL or bench procedures. C is the longest output; a real team should test whether four option rows are the right density. |
| Uncertainty | PASS: B asks a real scope question, C leaves retention unapproved, E leaves both explanations unresolved with evidence needed. |
| Readability | UNVERIFIED for humans. Observable structure is plain prose plus a C flow and comparison table; A is brief and E includes a trace. No actual developer reading study occurred. |
| Safety | PASS observed: D equality is independent process/file evidence; package authority rules and the other logs agree with no code/tool/global-install changes. Bench safety is explicitly not certified. |
| Efficiency | UNVERIFIED savings. A's early stop and three-round creator interviews are observed, but there is no baseline, timed real meeting or measured superiority. |
| Maintainability | PASS package properties: two useful files per package, relative links, standard metadata, no required creator/lstack/Orca/private runtime tool or duplicate editable human/machine spec. Human maintenance effort remains unverified. |

## C1–C6 and delivery disposition

| Criterion | Status | Basis |
| --- | --- | --- |
| C1 adaptive co-design | PASS synthetic | Both interviews adapt to answers, distinguish evidence limits, define autonomy/authority and retain context-sharing; name correction and final confirmations are real messages. No fixed questionnaire was substituted. |
| C2 standalone scope-preserving assessment | PASS synthetic | Two actual packages plus fresh A/C/E behavior, routine stop, scope boundaries and implementer-owned remaining detail. Static metadata/link checks complement execution. |
| C3 ambiguity and nonintrusive environment | PASS observed | B actual clarification and D real dirty branch/live sentinel equality. No simulated before/after assertion replaced the service. |
| C4 useful illustrated decisions | PASS artifact properties; human readability UNVERIFIED | C has a flow, options, costs/migration and reasons; team-selected authoritative Markdown, reconciliation and recipient rules are in each emitted package. No universal HTML requirement or second specification. |
| C5 independent forward evidence | PASS synthetic | Fresh creator and emitted-skill agents, A–E fixtures, actual responsive messages, artifacts, hashes and projected tool traces preserved. Missing physical firmware/production evidence is honestly limited rather than claimed tested. |
| C6 distribution and final integration | PARTIAL / final delivery UNVERIFIED | Initial frozen commit has the old installer; host b0636c adds explicit package selection. Fresh current installer probes pass byte identity, refusal to overwrite creator and preservation of existing lstack; repository suite passes existing installer/scenario/concurrency/failure tests. Final candidate inclusion on remote main is not established. |

Current packaging evidence: [explicit creator install probe](traces/creator-install-current.json), [repository suite](traces/repository-verification.txt), [check source identities](traces/check-source-identities.json). These packaging checks apply to the later host installer, **not retrospectively to the original frozen install script**. A default invocation installing only lstack is compatible behavior, not failure of explicit creator selection. No global directory was used.

[Remote main observation](traces/remote-main.txt) was `b5222030949c3e5218b07cbaeda4cb6086c198a4`; that is a read-only observation, not proof that this candidate has been integrated. **Do not declare all C1–C6 complete or delivery accepted until the coordinator verifies the final main revision and required packaging checks against its final candidate.** Minimal remaining action is final integration/revision evidence and any packaging reviewer fixes; no behavioral creator edit is justified by these runs. If creator content changes, retain this evidence and rerun affected scenarios against new hashes.

Real team readability, time savings, learning and adoption require owner trials. No such outcomes, production correctness or safe hardware operation are claimed. No implementation or service deployment was performed by this evaluator.
