# Create your team skill

From this repository, choose the directory your agent reads:

```sh
sh scripts/install.sh "$HOME/.agents/skills" tech-refine-skill-creator
```

This installs only the creator and refuses existing entries. The original one-argument command still installs lstack. For upgrades, review the Git diff, retain a backup and deliberately move the old entry aside before retrying. No global installation was performed during development.

Open a fresh agent conversation in your project and copy:

> Use $tech-refine-skill-creator to explore this project and help our team create its own technical refinement skill for already scoped items. Inspect available context, then ask a few high-value questions. Co-design our terminology, decision boundaries and outputs. Generate the package in a new repository directory we agree on; do not install or alter services yet.

Expect an initial conversation about the purpose of current discussion, where time goes, learning to retain, decision authority and representative items that need or can skip refinement. It should build on accessible evidence, not impose a questionnaire or roles. Confirm the generated name, triggers, output, completion and maintenance location.

Ask the agent to execute representative cases, inspect the generated SKILL.md and supporting files through Git review, and retain actual traces and limits. Synthetic tests cannot establish meeting savings or real human readability.

To install a generated skill, replace the example source path below and select your client's skill directory. This refuses an existing directory or symlink:

```sh
python3 -c 'import pathlib, shutil; source=pathlib.Path("path/to/generated-skill"); target=pathlib.Path.home()/".agents/skills"/source.name; assert not target.exists() and not target.is_symlink(), "Target exists"; shutil.copytree(source, target)'
```

Open a fresh session and invoke `$your-team-skill-name` with the scoped item and team context. Only the generated directory is needed; the creator and lstack are not runtime dependencies. Do not copy secrets or private context into a shared package.

After a trial, report an item, confusing output, missing or unnecessary decisions, time spent and corrections. Ask the creator to improve the existing package, review the diff and rerun affected cases. Maintain one authoritative record. Real readability, learning and meeting efficiency await team feedback.

Research, plan review and synthetic evidence live beside this guide. Evaluation example packages illustrate test teams, not prescribed workflows.
