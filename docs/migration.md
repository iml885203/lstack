# Upgrade from Orca PO Delivery

The installer publishes one `lstack` package. An existing `orca-po-delivery` entry can stay in place while you switch its callers. The installer leaves existing skills, aliases and agent settings alone.

## Switch callers

1. Pin the approved revision. Record the current instructions, skill selections, package paths and symlink targets for each agent and workspace. Back up those entries outside active discovery roots.
2. Run `sh scripts/install.sh "$HOME/.agents/skills"` with the destination your agent reads. If `lstack` is already present, stage and verify the candidate in a separate directory, then back up and replace the existing package during the cutover.
3. Update explicit skill names and fallback paths in live instructions. Point bot and workspace aliases or linked skill selections to `lstack`. Keep orchestration available where agents dispatch work.
4. Open fresh sessions at each entry point. Confirm that `lstack` resolves to the approved `SKILL.md` and its `references/core.md`, then replay the applicable [verification examples](verification.md).
5. Once callers have switched, retire the old entries manually by moving them outside discovery. Check other runtimes before moving a shared directory. An old alias or fallback path can still depend on it.

## Roll back

Pause new delivery decisions. Restore the backed-up package, aliases, instructions and linked skill selections, and remove only the entries created during cutover. Open fresh sessions, confirm the restored entry resolves and replay an affected workflow. Keep delivery records and evidence from the cutover.
