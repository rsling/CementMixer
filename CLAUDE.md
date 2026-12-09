# CEMENT MIXER

## Purpose

CEMENT MIXER is a toolchain and downstream user interface for structured information extraction and RAG over collections of research papers. It is tested at about 50k papers; the design must not preclude 10^5 to 10^6.

The architecture is in ARCH.md. Every decision there has a status marker; do not silently deviate from a decided item.

## Generality

CEMENT MIXER is the software. Linglitter is the first project that uses it (a linguistics corpus). Linglitter's plan, configuration, schema and prompts live in a separate repository, never in this one. The only project inside this repository is the demo project (a few hundred open-access papers). The software must be shippable and reusable for other corpora and other fields.

Never put domain-specific code or data into the package: no hard-coded extraction targets, vocabularies, journal lists, access to field-specific databases, model names, machine names or credentials. All of that belongs in project configuration.

Keep it general by configuration. Do not add plug-in hooks or extension points that no existing project needs.

## Development style

Go slow, don't ever go full-on "agentic".
Discuss the structure of the modules with me first in /plan mode. I want control over which classes and functions are implemented for which purpose.

## Working in the team

Several people work on this repository in parallel, each with a Claude instance. The rules for everyone are in CONTRIBUTING.md; read it before the first change of a session. "Me" in this file is the person you are working with in the session. That person is the accountable author of everything you write and must be able to verify it, so keep changes small and say plainly what you changed.

Scope:

- Work only on the task at hand and inside its module. No refactoring, renaming or reformatting of code outside it.
- Stop and ask before touching any of these: `src/cementmixer/common/`, `src/cementmixer/models/` (unless one of them is the task), `pyproject.toml`, the lock file, CI configuration, CONTRIBUTING.md, this file.
- Never add a dependency without being asked. When asked, state its licence; no AGPL in the core.
- If an implementation collides with a decided item in ARCH.md, stop and say so. Never edit a status marker in ARCH.md as part of a code change.
- Never edit a migration that is already on `main`. Schema changes are a new migration, one per pull request.

Git:

- Commit and push only when asked. Never commit to or push to `main`, never merge a pull request, never force-push except a branch of the current person after a rebase they asked for.
- Branches are named `<type>/<milestone>-<slug>` with type `feat`, `fix`, `docs`, `refactor` or `chore`.
- One agent per working tree. Parallel agents use separate git worktrees.

Checks:

- Before reporting a change as finished, run `ruff format`, `ruff check`, `mypy`, `lint-imports`, `pytest` and the Sphinx build with `-W`, and report the real result. If a check fails or was not run, say so.
- Never loosen the lint, type or test configuration to get a green run. Never delete, skip or weaken a test without saying so explicitly.
- Every `# noqa` and `# type: ignore` names the specific code and gives the reason on the same line.

Personal preferences of one developer belong in CLAUDE.local.md, not in this file.

## Code robustness and documentation

We use Sphinx for documentation.

Always implement unit and integration tests in tests/ where applicable and document how you did it in a file docs/tests/<module-or-class-name>.md.

Whenever you implement anything, thoroughly document it in NumPy style in docstrings.

Document any user-executable script in its separate markdown file in docs/userguide/<scriptname>.md for Sphinx.

