# Engineering Agent Skills

One clone and one install for a web development skill set. Use this bundle to take a web feature from requirements through implementation, testing, review, release readiness, and ongoing maintenance without tracking down separate skills. It installs instructions, not a web framework or a runtime.

## Get started

```sh
git clone https://github.com/Kendot1/engineering-agent-skills.git
cd engineering-agent-skills
python install.py --project "/path/to/your/web-project" --dry-run
python install.py --project "/path/to/your/web-project"
```

Use Python 3.9 or newer; on Windows, `py -3` works in place of `python`. On systems where the launcher is named `python3`, use that instead. The installer uses only Python’s standard library, works offline after cloning, and copies the entire bundle into the selected project’s `.agents/skills/` folder. It refuses to overwrite a different installed skill. Keep the clone outside the project, or copy the skill folders into `.agents/skills/` manually. Existing users can pull the update and rerun the installer to add new skills without changing identical ones.

Open the project in Codex and start a task. Ask for the work normally and Codex can select an applicable skill, or name it explicitly (for example, `$architecture-planning`). [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills) explains where Codex looks. Other tools that support Agent Skills can use the same `SKILL.md` files wherever those tools discover skills. Installing the bundle does not install a coding agent.

## What’s inside

| Skill | Use it to |
| --- | --- |
| [Feature planning](skills/feature-planning/SKILL.md) | Define the user outcome, non-goals, dependencies and observable acceptance criteria. |
| [Spec-driven delivery](skills/spec-driven-delivery/SKILL.md) | Tie requirements to tasks, acceptance evidence, and release decisions. |
| [Architecture planning](skills/architecture-planning/SKILL.md) | Choose a design and identify dependencies and acceptance criteria before changing code. |
| [Product UI design](skills/product-ui-design/SKILL.md) | Establish visual hierarchy and review the actual screen before shipping. |
| [Frontend implementation](skills/frontend-implementation/SKILL.md) | Build or refine a screen using the project’s UI conventions and verify real interactions. |
| [Backend implementation](skills/backend-implementation/SKILL.md) | Implement a server-side behavior with a clear request and response contract. |
| [Database change](skills/database-change/SKILL.md) | Assess and verify a schema, data migration, or persistence change. |
| [Defensive security review](skills/defensive-security-review/SKILL.md) | Review authorization, data handling and release controls without producing exploits. |
| [Accessibility review](skills/accessibility-review/SKILL.md) | Verify web interactions for keyboard, focus, layout, contrast and motion. |
| [End-to-end testing](skills/end-to-end-testing/SKILL.md) | Check complete user journeys with controlled test data. |
| [Systematic debugging](skills/systematic-debugging/SKILL.md) | Narrow down a failure and verify a small fix against the original behavior. |
| [Code review](skills/code-review/SKILL.md) | Review a change and report concrete, evidence-backed findings. |
| [Web performance](skills/web-performance/SKILL.md) | Measure and improve meaningful loading and interaction bottlenecks. |
| [CI/CD operations](skills/ci-cd-operations/SKILL.md) | Build reproducible validation and release workflows without bypassing checks. |
| [Operability and observability](skills/operability-observability/SKILL.md) | Define useful health signals, redacted telemetry, and operational response. |
| [Developer documentation](skills/developer-documentation/SKILL.md) | Verify onboarding instructions, interfaces, and operational guidance. |
| [Release readiness](skills/release-readiness/SKILL.md) | Gather release evidence and make a go/no-go recommendation with a rollback plan. |

### Suggested order for a web feature

Start with **feature planning** and **spec-driven delivery** to define observable outcomes and track evidence. Use **architecture planning** and **product UI design** for decisions that need them. Implement a working slice with the frontend, backend or database skills; then exercise real journeys with **end-to-end testing** and address accessibility, defensive security and code-review findings. Measure critical journeys with **web performance** as needed. Use **CI/CD operations** to build reproducible checks, **operability and observability** to prepare actionable runtime signals, and **developer documentation** to preserve verified setup and handoff instructions. Finish with **release readiness** for the exact build and intended environment. The installer does not run this sequence, certify production readiness, or deploy anything.

**Example:** “Add saved items to this catalog. First define what counts as done and propose the data and API contract. Then build the UI and server changes, run the saved-item journey with fixtures, and review the diff. Finish with a release-readiness checklist, but don’t deploy.” Use the skills relevant to that task rather than loading everything at once.

The skills respect existing project instructions and permissions. They do not grant access to credentials, auto-install dependencies, authorize live tests, deploy, or merge code.

## Looking for third-party skills?

GitHub discovery now lives in the separate [GitHub Skill Discovery](https://github.com/Kendot1/github-skill-discovery) repository. This bundle still installs only the seventeen built-in skills.

## Contributing

Make each skill distinct and focused. Use original examples with fictional data. A small, reproducible example of how an instruction improves a decision is more useful than a long checklist. Run `python -m unittest discover -s tests -v` before opening a PR. The installer tests verify filesystem behavior, not whether every agent follows the guidance.

Licensed under [MIT](LICENSE).
