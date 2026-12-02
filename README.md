# lstack

**English** · [繁體中文](README.zh-TW.md)

lstack is an Agent Skill for taking an engineering task from request to a verified result. It gives your coding agent a workflow for deciding what to check, recording the evidence and delivering the result within the permissions you give it. Use it for everyday maintenance, bug fixes, pull requests and releases. Orca users can also track work and delegate it through an Item.

## Get started

You need Git, a POSIX shell and an agent that loads Agent Skills. Clone the public repository using the command below. Replace `$HOME/.agents/skills` with the directory your agent reads, such as `$HOME/.claude/skills` for Claude Code.

```sh
git clone https://github.com/iml885203/lstack.git
cd lstack
sh scripts/install.sh "$HOME/.agents/skills"
test -f "$HOME/.agents/skills/lstack/SKILL.md"
```

The last command exits successfully without printing anything when the skill entry exists. The installer stops if lstack is already installed. If you are upgrading from Orca PO Delivery, see the [migration and rollback guide](docs/migration.md).

Open a new agent session in the project you want to work on and try this prompt.

> Use lstack to investigate why the status page shows the wrong label. Reproduce the issue and report the evidence, the likely cause and anything you could not verify. Leave the project files untouched.

Expect a report with the reproduction steps, observed behavior and any gaps. For a change, tell the agent what should happen and where you want delivery to end, such as a PR ready to merge or a verified release to a test environment.

## How delivery works

![lstack delivery flow. Choose a task playbook and endpoint, agree on acceptance criteria, check the candidate and review it as needed, confirm evidence and permission, then deliver and verify the result. If evidence or permission is missing, pause before delivery.](docs/workflow.svg)

- **Routine maintenance.** Replay the affected behavior and run the project checks. Verify the result on main if direct integration is authorized.
- **Bug fix for a PR.** Reproduce the original bug, check the fix and follow checks and review on the latest PR commit until it is ready to merge.
- **Release to a test environment.** Review the candidate against the release criteria. After an authorized deployment, verify the deployed revision and behavior.

Run `python3 examples/check_scenarios.py` with Git, Python 3 and a writable temporary directory to replay all three paths locally. Expect three passing scenarios using disposable Git repositories and simulated PR and deployment records. See the [example guide](examples/README.md) and the [full verification suite](docs/verification.md).

## Reference

Also available: **tech-refine-skill-creator** co-designs an independent team skill for technical refinement of already scoped items. See [installation, invocation and feedback](docs/tech-refine/usage.md). It does not require adopting lstack's delivery workflow.

- [Core delivery rules](skills/lstack/references/core.md) · [Task playbooks](skills/lstack/references/tasks/index.md) · [Delivery endpoints](skills/lstack/references/delivery/index.md)
- [Feature Readiness](skills/lstack/references/feature-readiness.md) · [Orca Items and delegation](skills/lstack/references/orca.md)
- [Sources](docs/provenance.md)

## License

[MIT](LICENSE)
