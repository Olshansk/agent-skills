---
name: olsh-python-uv-app-skill
description: Scaffold a standalone Python CLI project with uv, a packaged command, Make targets, pytest and Ruff. Use for new Python app starters or to selectively adopt the templates in an existing app.
---

# olsh-python-uv-app-skill

- [Generate a starter](#generate-a-starter)
- [Adapt and verify](#adapt-and-verify)

## Generate a starter

1. Check the requested location and existing checkouts. Follow the user's project design workflow before creating a new project. Show the command, example input and expected output as the first test case.
2. Use a new directory named after the CLI in lowercase kebab case. Resolve the script relative to this skill directory. For example, from the skill directory run

```sh
uv run --no-project scripts/scaffold.py ~/workspace/weather-cli
```

3. For an existing destination, generate in a temporary parent with the same project name and compare only the requested files. Preserve existing package names, dependency groups, Make targets, tests and local changes.

## Adapt and verify

- The [templates](assets/template/) define a packaged command in `pyproject.toml`, a small `src/app` module, subprocess tests, a Makefile, ignore rules and a README. The generator replaces `@project@` with the directory name.
- In the generated directory run `make help`, then `make setup` to create the local environment and lockfile. Run `make run` to check the default greeting.
- Replace the greeting, CLI tests and README example together with the requested behavior. Use `uv add` for runtime dependencies and `uv add --dev` for developer tools.
- Run `make check` and exercise the documented command. Include `uv.lock` with the project sources. Report the destination, command, observed output and checks.
