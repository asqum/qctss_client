# Contributing

The development guide for this project. Developers and coding agents both follow it.

## Editing this guide

Coding agents load this file into their context, so keep it short: add only rules that cannot be
inferred from the code, say each in as few lines as it needs, and merge or remove text that repeats
another part. Write for people first: clear headings, full sentences, and no shorthand that only an
agent would understand. When a rule can be checked by a test or a lint rule, add the check and keep
only a short note here.

Rules for everyone go here. [AGENTS.md](AGENTS.md) holds only the rules for coding agents.

## Development

The package supports Python 3.9 and later, so do not use syntax or library features newer than 3.9.
Install it in editable mode with the development tools:

```bash
pip install -e ".[dev]"        # add ",docs" to also build the documentation
```

| Command                                      | What it does                                         |
| -------------------------------------------- | ---------------------------------------------------- |
| `ruff check src`                             | Lints the package with the rules in `pyproject.toml` |
| `ruff format src`                            | Formats the package                                  |
| `sphinx-build -W -E -b html docs docs/_dist` | Builds the documentation; warnings fail the build    |

[docs/README.md](docs/README.md) describes building the documentation with Docker and previewing it.

## Documentation

The documentation is built with Sphinx from `docs/` and deployed to GitHub Pages on every push to
`main`. The workflow builds with `-W`, so build it locally before pushing changes to docstrings or
`docs/`.

- Write docstrings in Google style (`Args:`, `Returns:`, `Raises:`), with the type in parentheses:
  `token (str): The token string to save.`
- When you add a public module, add its page under `docs/apidoc/` with an `automodule` block, as the
  other pages there do, and list it in the `toctree` of its folder's `index.md`.
- The build does not run the notebooks in `docs/basic_usage/` (`nb_execution_mode = "off"`), so
  commit them with their outputs.

## Releases

The version lives in `__version__` in `src/qctss_client/__init__.py`. Bump it in its own commit,
`chore: bump to X.Y.Z`, and tag the released commit `X.Y.Z`, without a `v` prefix.

## Git Commit Message Style

A simplified version of the Angular commit convention. Always write commit messages in **English**.

### Format

```
<type>(<scope>): <subject>

<body>            ← optional
```

- `(<scope>)` is optional; omit it when a change spans multiple areas: `<type>: <subject>`.
- No footer (no `BREAKING CHANGE:`, `Closes #xx`, etc.).

### Type

Use only the following:

| type       | When to use                                                                                         |
| ---------- | --------------------------------------------------------------------------------------------------- |
| `feat`     | New features, feature enhancements, adding tests                                                    |
| `fix`      | Bug fixes, typo fixes in code and messages                                                          |
| `perf`     | Performance improvements (caching, fewer requests, lazy imports)                                    |
| `refactor` | Structural changes with no behavior change (moving, splitting, unifying patterns)                   |
| `docs`     | Documentation only: docstrings, `docs/`, README, GETTING_STARTED.md, CONTRIBUTING.md, AGENTS.md     |
| `chore`    | Version bumps, dependencies and `pyproject.toml`, docs build config (`conf.py`, Docker), formatting |
| `ci`       | GitHub Actions workflows in `.github/workflows/`                                                    |
| `revert`   | Reverting a previous change                                                                         |

Differences from Angular: `style`, `test`, and `build` are **not** used.
Tests go under `feat` (or in the same commit as the feature); pure formatting goes under `chore`.

### Scope

Pick the scope by where the change lives:

- **Code**: the subpackage or module under `src/qctss_client/`, without `.py`
  e.g. `client`, `models`, `utils`, `exceptions`, `cli`, `websocket_manager`
- **Docs**: the module the documentation is about, e.g. `docs(models): …`
- **Dependencies and packaging**: `pyproject`
- Changes spanning several areas: omit the scope

### Subject

- Imperative mood, start with a present-tense verb: `add`, `update`, `remove`, `implement`, `handle`, `enhance`…
- Lowercase first letter (the scope keeps its own casing); no trailing period.
- Say clearly _what_ changed; add the reason with `to ...` / `for ...` when useful.
- One subject describes one thing; split unrelated changes into separate commits.
- Never leave it empty or vague (avoid things like `fix(utils): error code enum` or `feat(models): repr html imple.`).

### Body (optional)

Only write one when the subject cannot cover the change. Leave a blank line after the subject,
then use a bullet list (`-`), each item starting with a past-tense verb
(`Introduced`, `Updated`, `Refactored`, `Removed`, `Added`…).

### Splitting commits

- One commit per logical change.
- Change the code first, then its documentation pages in a separate `docs` commit, e.g.:
  1. `feat(models): add the configuration models`
  2. `docs(models): add the pages of the configuration models`

### Examples

```
feat(client): add config access
```

```
fix(utils): correct the values of the error code enum
```

```
docs(models): add the pages of the configuration models
```

```
chore: bump to 0.5.1
```

```
feat: add pagination to the configuration list

- Added the page parameters to the configuration getters in the client.
- Introduced a model for a page of configurations.
```
