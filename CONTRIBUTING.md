# Contributing to CEMENT MIXER

These are the working rules for everyone who changes this repository, with or without Claude. They are short on purpose and they are binding. If a rule gets in the way, propose a change to this file; do not work around it.

New to working this way? Read `docs/devguide/workflow.md` first. It walks through one change from start to finish and explains why the rules exist.

The rules for Claude agents are in `CLAUDE.md`. They say the same thing from the agent's side.

## 1. Roles

- **Maintainer** (Roland Schäfer). Approval by the maintainer is required for changes to:
  - `ARCH.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `docs/roadmap.md`
  - `pyproject.toml`, the lock file, CI configuration
  - `src/cementmixer/common/`, `src/cementmixer/models/`
  - database migrations
- **Track owner.** One person per roadmap track (A extraction, B retrieval, C inference). The track owner keeps the track's milestones moving and is the first contact for questions about its modules.
- **Author.** Every pull request (PR) has exactly one accountable human author. The author has verified the diff before asking for review and can explain every change in it. "Claude wrote it" is not an answer in review.

## 2. Branches and merging

- `main` is protected. It changes only through pull requests and is always green.
- One branch per change, named `<type>/<milestone>-<slug>`, for example `feat/m2-grobid-client`. Types: `feat`, `fix`, `docs`, `refactor`, `chore`. Work outside a milestone drops the milestone part.
- Branches are short-lived: aim to merge within a week. A milestone is several PRs, not one.
- Update a branch by rebasing on `main`, not by merging `main` into it.
- Do not force-push a branch that someone else has checked out.
- One concern per PR, about 400 changed lines not counting tests. Split larger ones.
- A PR is merged when CI is green and one human other than the author has approved it. Paths listed in section 1 additionally need the maintainer. A review by Claude is welcome in addition, never instead.
- PRs are squash-merged. The PR title becomes the commit message: one imperative sentence that says what the change does ("Add stem collision check to importer"), not "Fix stuff".
- The author merges after approval and deletes the branch.

## 3. Design and architecture

- The structure of a module — which classes and functions exist and why — is discussed before it is implemented. With Claude this happens in plan mode. State the agreed structure in the PR description so the reviewer can check the code against it.
- `ARCH.md` is authoritative. Every decision there has a status marker. Code never silently deviates from a `[decided]` item.
- Changes to `ARCH.md` go in their own PR. A code PR does not edit status markers. If an implementation collides with a decided item, stop and open an `ARCH.md` PR first.

## 4. Shared parts

Three tracks work in parallel. These are the places where they collide.

- **Migrations.** One migration per PR. A merged migration is never edited; a correction is a new migration. Numbers are settled at merge time: if someone else's migration merged first, rebase and renumber yours.
- **`common` and `models`.** A change needed by a stage goes in a separate, small PR that merges first. Do not bundle it into the stage PR.
- **Dependencies.** A new dependency gets its own PR that states the licence. No AGPL-licensed dependency in the core (`ARCH.md`, section 12). The lock file is committed with it.

## 5. Code style

- `ruff format`, `ruff check` and `mypy` (strict) with the settings in `pyproject.toml` decide style questions. Do not argue formatting in review.
- Every `# noqa` and `# type: ignore` names the specific code and gives the reason on the same line.
- Public functions, classes and modules have NumPy-style docstrings.
- The public API is fully typed. Data crossing an external boundary (configuration, HTTP, model output) is validated with Pydantic. No untyped dictionaries passed between functions.
- `logging`, not `print`. `pathlib`, not string paths. No module-level mutable state. No bare `except`.
- **Generality.** Nothing specific to a corpus or an installation in `src/` or `tests/`: no domain terms, model names, host names, addresses or credentials. That belongs in project configuration.
- Stages import `common` and `models`, never each other. import-linter enforces this.

## 6. Tests and definition of done

- Unit tests use no network and no real services. Use fake HTTP endpoints and the local mode of the Qdrant client.
- Integration tests are marked `@pytest.mark.integration` and run on the demo project. Unit tests run on every PR; integration tests run nightly and before a milestone is closed.
- A bug fix starts with a test that fails without the fix.
- Nobody deletes, skips or weakens a test to get a green run without saying so in the PR description.

A change is done when it has:

1. the code, with docstrings;
2. unit tests and, where applicable, integration tests in `tests/`;
3. the test description in `docs/tests/<module-or-class-name>.md`;
4. a page `docs/userguide/<scriptname>.md` for every user-executable command;
5. a Sphinx build without warnings (`sphinx-build -W`);
6. the status in `docs/roadmap.md` updated when a milestone is completed.

## 7. Tracking

- One GitHub issue per milestone. PRs link to it.
- `docs/roadmap.md` is the only status record. There is no project board.

## 8. Review checklist

For the author before requesting review, and for the reviewer:

- [ ] The diff contains one concern and nothing unrelated.
- [ ] It matches the structure agreed for the module and does not contradict `ARCH.md`.
- [ ] Nothing domain- or installation-specific has entered `src/` or `tests/`.
- [ ] Tests cover the new behaviour and fail without the change.
- [ ] No test was removed, skipped or weakened without explanation.
- [ ] Every suppression (`noqa`, `type: ignore`) has a code and a reason.
- [ ] Docstrings, test description and user guide page are present.
- [ ] Shared parts (section 4) are in their own PR.
