# Verify lstack

Prerequisites are Git, POSIX shell and Python 3. Provide a writable `TMPDIR`. On a managed host use the approved scratch directory for the entire task.

```sh
python3 scripts/verify.py
```

This runs the Quick Start installer in a fresh skills root, checks the installed package and its links, and replays the local Git and deployment fixtures. It also checks that the installer preserves an existing legacy skill, alias and settings, and refuses to overwrite an installed lstack. The scenario decisions are fixture assertions. Live agents apply the documented rules to each project’s evidence and authority.

## Installer recovery

Each destination has one installer lock. The installer stages lstack under the lock and publishes it by moving it into place. The verification suite exercises 12-way contention and injected failures during staging and on either side of the publication move, with a clean retry.

Locks are per package: `.lstack-install.lock` or `.tech-refine-skill-creator-install.lock`. The optional second installer argument selects the package; recovery below applies to the selected package and its matching lock. Creator-specific independent installation checks are recorded in [packaging review](tech-refine/packaging-review.md).

If a process was forcibly killed, first make sure no installer is running. Inspect the hidden `.lstack-install.lock` and the destination. If the package was already moved into place, verify it before deciding whether to keep it or move it aside. Move the stale lock outside the destination before retrying.

## Workflow diagram

The English and Traditional Chinese READMEs use relative SVG paths from the Git checkout. Open them on GitHub or render them locally. On macOS, run `qlmanage -t -s 760 -o "$TMPDIR" docs/workflow.svg docs/workflow.zh-TW.svg` to preview both. The diagrams supply their own background, edge and text colors for both GitHub themes.
