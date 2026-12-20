# Engineering Agent Skills

A curated, project-local bundle of **17 engineering skills** for coding agents: clarify a feature, design it, implement it, test the real behavior, and prepare evidence for a release decision. Each skill is a focused `SKILL.md` file, not a framework, runtime, autonomous deployment system, or guarantee of code quality.

## Choose the right tool

| Repository | Use it when you want to… |
| --- | --- |
| **Engineering Agent Skills** | Install a known set of guidance for planning, architecture, frontend, backend, data, testing, security, and release work. |
| [GitHub Skill Discovery](https://github.com/Kendot1/github-skill-discovery) | Search external GitHub repositories, inspect pinned revisions, select skills, and explicitly review before installation or packaging. |

The curated bundle never fetches or installs third-party skills.

## Repository layout

- `skills/<name>/SKILL.md`: the individual skill instructions.
- `install.py`: copies the curated skills into an existing project without overwriting differences.
- `tests/`: offline installer fixtures and compatibility checks.

## Install in a project

Keep the bundle clone outside the target project. Use Python 3.9 or newer (`py -3` in Windows Command Prompt or `python3` where needed).

```sh
git clone https://github.com/Kendot1/engineering-agent-skills.git
cd engineering-agent-skills
python install.py --project "/path/to/web-project" --dry-run
python install.py --project "/path/to/web-project"
```

Replace the example path with an existing project folder (such as `C:\Projects\web-project` on Windows). The dry run reports what would be added without creating files. A successful install places the bundle in the project’s `.agents/skills/`; rerunning it with identical files makes no changes. It works offline after cloning and needs only the Python standard library.

Open the target project in Codex. Ask for the task normally or choose a skill by name, for example `$frontend-implementation`. See [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills) and use the equivalent project skill location in other Agent Skills tools.

### Update an existing install

1. Update and review the **bundle clone**, not the project’s installed copy. Run the dry run above. Missing skills can be added and identical files stay put; any differing installed skill stops the whole install before writes.
2. Compare the installed and new `SKILL.md` (for example, use `git diff --no-index` with those two paths; exit code 1 means they differ). If you know the previous bundle revision, `git diff OLD_REVISION HEAD -- skills` shows what changed in the bundle. If you want to replace a copy, move only that reviewed skill’s **whole folder** from `.agents/skills/` into a backup outside that directory. Leave unrelated skills alone.
3. Run the dry run again, then install. Keep the backup until you’ve checked the result. If you want to keep a customization, merge the changes you want into that project copy by hand; the bundle installer won’t overwrite it.

## Pick the skill for your next decision

| If you need to… | Start here |
| --- | --- |
| Define scope and what counts as done | [Feature planning](skills/feature-planning/SKILL.md) for behavior and non-goals; [Spec-driven delivery](skills/spec-driven-delivery/SKILL.md) to link approved requirements to tasks and proof. |
| Resolve a design choice | [Architecture planning](skills/architecture-planning/SKILL.md) for boundaries and tradeoffs; [Product UI design](skills/product-ui-design/SKILL.md) for hierarchy, real content, and narrow layouts. |
| Build the smallest working slice | [Frontend implementation](skills/frontend-implementation/SKILL.md) for controls and states; [Backend implementation](skills/backend-implementation/SKILL.md) for contracts and effects; [Database change](skills/database-change/SKILL.md) for data and rollout safety. |
| Prove the outcome or fix a failure | [End-to-end testing](skills/end-to-end-testing/SKILL.md) for an actual user journey; [Systematic debugging](skills/systematic-debugging/SKILL.md) for an unexplained defect; [Accessibility review](skills/accessibility-review/SKILL.md) or [Web performance](skills/web-performance/SKILL.md) for a specific quality boundary. |
| Review and prepare a release | [Code review](skills/code-review/SKILL.md) for changed behavior; [Defensive security review](skills/defensive-security-review/SKILL.md) for access and data boundaries; [CI/CD operations](skills/ci-cd-operations/SKILL.md) for reproducible checks; [Release readiness](skills/release-readiness/SKILL.md) for a go/no-go on the exact candidate. |
| Leave the next person a usable handoff | [Developer documentation](skills/developer-documentation/SKILL.md) for tested setup, contracts, and runbooks; [Operability and observability](skills/operability-observability/SKILL.md) for signals and response. |

**Example:** “Add saved items to the catalog. Agree on what should survive reload. Build the list action and its server behavior using the existing components and handler. In a browser, save an item, reload, and check it is still saved. Update the setup docs only if the steps changed; don’t deploy.”

Use the relevant skills, not the whole table for every task. A build, mock, or screenshot is useful evidence only for what it actually checks. The skills don’t grant credentials, authorize live tests, deploy, or merge.

## Quality and safety principles

- Tie every change to an observable requirement. Prefer a small working slice over unnecessary architecture or filler UI.
- Verify real controls, error states, accessibility, and persisted effects. A mock, build, or screenshot proves only the boundary it exercises.
- Keep credentials, live data, destructive operations, and release decisions within the project's authorized scope. Record blocked or unrun checks instead of treating them as passed.
- Test changes to the bundle in disposable project directories. Preserve custom installed skills and keep the review-before-replace upgrade procedure.

## Contributing

Make each skill focused on a different decision. Prefer one task-specific example to a long checklist. Run `python -m unittest discover -s tests -v` before opening a PR. The installer tests verify filesystem behavior, not how an agent uses the guidance.

Licensed under [MIT](LICENSE).
