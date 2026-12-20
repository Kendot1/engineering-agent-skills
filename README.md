# Engineering Agent Skills

One clone and one install for a complete web development skill set. Use this bundle to take a web feature from design through implementation, testing, and review without tracking down seven separate skills. It installs instructions, not a web framework or a runtime.

## Get started

```sh
git clone https://github.com/Kendot1/engineering-agent-skills.git
cd engineering-agent-skills
python install.py --project "/path/to/your/web-project" --dry-run
python install.py --project "/path/to/your/web-project"
```

Use Python 3.9 or newer; on Windows, `py -3` works in place of `python`. On systems where the launcher is named `python3`, use that instead. The installer uses only Python’s standard library, works offline after cloning, and copies the entire bundle into the selected project’s `.agents/skills/` folder. It refuses to overwrite a different installed skill. Keep the clone outside the project, or review the installer and copy the seven skill folders into `.agents/skills/` manually.

Open the project in Codex and start a task. Ask for the work normally and Codex can select an applicable skill, or name it explicitly (for example, `$architecture-planning`). [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills) explains where Codex looks. Other tools that support Agent Skills can use the same `SKILL.md` files wherever those tools discover skills. Installing the bundle does not install a coding agent.

## What’s inside

| Skill | Use it to |
| --- | --- |
| [Architecture planning](skills/architecture-planning/SKILL.md) | Choose a design and identify dependencies and acceptance criteria before changing code. |
| [Frontend implementation](skills/frontend-implementation/SKILL.md) | Build or refine a screen using the project’s UI conventions and verify real interactions. |
| [Backend implementation](skills/backend-implementation/SKILL.md) | Implement a server-side behavior with a clear request and response contract. |
| [Database change](skills/database-change/SKILL.md) | Assess and verify a schema, data migration, or persistence change. |
| [Defensive security review](skills/defensive-security-review/SKILL.md) | Review authorization, data handling and release controls without producing exploits. |
| [End-to-end testing](skills/end-to-end-testing/SKILL.md) | Check complete user journeys with controlled test data. |
| [Code review](skills/code-review/SKILL.md) | Review a change and report concrete, evidence-backed findings. |

**Example:** “Add saved items to this catalog. First propose the data and API contract. Then build the UI and server changes, run the saved-item journey with fixtures, and review the diff.” Use the skills relevant to that task rather than loading everything at once.

The skills respect existing project instructions and permissions. They do not grant access to credentials, auto-install dependencies, authorize live tests, deploy, or merge code.

## Contributing

Make each skill distinct and focused. Use original examples with fictional data. A small, reproducible example of how an instruction improves a decision is more useful than a long checklist. Run `python -m unittest discover -s tests -v` before opening a PR. The installer tests verify filesystem behavior, not whether every agent follows the guidance.

Licensed under [MIT](LICENSE).
