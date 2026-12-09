# How we work: a gentle introduction

This page is for people who have not worked in a team with fixed rules for branches, reviews and tests before. It follows one change from the first idea to the moment it is part of the software. The rules themselves are in `CONTRIBUTING.md` in the repository root; this page explains what they mean in practice and why they exist.

## Why there are rules at all

Up to five people work on CEMENT MIXER at the same time, each with a Claude instance that writes most of the code. Claude is fast. That is the reason for the rules: a fast writer produces a lot of code that nobody has looked at, and three tracks working in parallel can break each other's work within a day.

The rules buy three things:

- **`main` always works.** Whatever you start from is known to pass all checks.
- **Every change has been seen by two people**: the one who made it and the one who reviewed it.
- **Nobody has to keep the whole project in their head.** The architecture is written down in `ARCH.md`, the plan in the roadmap, and the checks are automatic.

None of this is a judgement on your skills. Review comments are about the code, and everyone's code gets them, including the maintainer's.

## The words

| Term | Meaning |
|---|---|
| **`main`** | The branch that holds the current, working state of the software. Nobody commits to it directly. |
| **Branch** | Your private line of work, split off from `main`. Nothing you do there affects anyone else. |
| **Commit** | A saved step on your branch. |
| **Pull request (PR)** | The request to bring your branch into `main`. It shows the difference (the *diff*) and is where review happens. |
| **Review** | Another person reads the diff, asks questions, and approves or asks for changes. |
| **CI** | Continuous integration: the automatic checks (formatting, types, tests, documentation build) that run on every PR. |
| **Rebase** | Replaying your commits on top of the newest `main`, so that your branch is up to date. |
| **Squash merge** | When a PR is merged, all its commits become one commit on `main`. |
| **Migration** | A numbered script that changes the database schema from one version to the next. |

## One-time setup

```bash
git clone git@github.com:rsling/CementMixer.git
cd CementMixer
uv sync --locked --all-extras
source .venv/bin/activate
```

`uv sync` creates the virtual environment `.venv` and installs the package together with the development and documentation tools, in exactly the versions recorded in `uv.lock`. Install uv first if you do not have it (<https://docs.astral.sh/uv/>). Run `uv sync --locked --all-extras` again whenever `uv.lock` has changed on `main`.

Then read, in this order: `README.md`, `ARCH.md` (at least sections 1 to 6 and the sections of your track), `docs/roadmap.md`, `CONTRIBUTING.md` and `CLAUDE.md`. `CLAUDE.md` is what every Claude session in this repository is told; you should know what your agent has been instructed to do.

## One change, step by step

### 1. Know what you are doing

Your work belongs to a milestone in the roadmap, and the milestone has a GitHub issue. A milestone is too large for one change. Cut it into pieces that each do one thing and can be reviewed in under half an hour, roughly 400 changed lines without tests. "Stem computation with tests" is a good piece. "The `common` module" is not.

### 2. Start from a fresh `main`

```bash
git switch main
git pull
git switch -c feat/m2-grobid-client
```

The branch name is `<type>/<milestone>-<slug>`. The types are `feat`, `fix`, `docs`, `refactor` and `chore`.

### 3. Agree on the structure before writing code

Start Claude in plan mode and discuss which classes and functions the piece needs and what each is for. Do not let it write code yet. You decide the structure; Claude proposes and you correct. Check the proposal against `ARCH.md`. If something there is marked `[decided]` and you think it is wrong, that is a separate discussion with the maintainer and not something to change on the side.

Keep the outcome. It goes into the PR description later.

### 4. Implement in small steps

Let Claude implement one function or class at a time and look at each result before the next. The project's rule is "go slow": you are steering, not watching. A change counts as done when it has code with docstrings, tests, a test description in `docs/tests/` and a user guide page for every command (the full list is in `CONTRIBUTING.md`, section 6).

Commit whenever a step works:

```bash
git add src/cementmixer/parse/client.py tests/parse/test_client.py
git commit -m "Add GROBID client with endpoint rotation"
```

Commit messages on your branch are for you. They disappear in the squash merge.

### 5. Check locally

Run the same checks that CI runs. This is faster than waiting for CI to tell you.

```bash
ruff format .
ruff check .
mypy
lint-imports
pytest -m "not integration"
sphinx-build -W docs docs/_build/html
```

The commands assume that the virtual environment is active. CI runs the same six, except that it uses `ruff format --check .`, which reports unformatted files instead of rewriting them.

All of them must pass. If one fails, fix the cause. Do not silence it with `# noqa` or `# type: ignore` unless there is a real reason, and then write the reason next to it.

### 6. Verify the diff

Before anyone else sees your work, look at it yourself:

```bash
git diff main...HEAD
```

You are the author, and you are accountable for everything in the diff, whoever typed it. You should be able to say what each change does and why it is there. Typical things to catch at this point: files changed that have nothing to do with your task, a test that was quietly weakened, a model name or host name that slipped into the code, a helper that duplicates one in `common`.

### 7. Open the pull request

```bash
git push -u origin feat/m2-grobid-client
gh pr create
```

Or use the GitHub website. Write:

- a **title** that is one imperative sentence. It becomes the commit message on `main`.
- a **description** saying what the change does, the structure you agreed on in step 3, how you tested it, and anything the reviewer should look at closely. Link the milestone issue.

Then ask a colleague to review. Any human other than you may approve. If your PR touches one of the shared parts (see below), the maintainer must approve as well.

### 8. Review

The reviewer reads the diff and comments. Expect questions and requests for changes; a PR that is approved without a single comment is the exception. Answer every comment, either with a change or with a reason. Push further commits to the same branch; the PR updates itself.

When you are the reviewer: go through the checklist in `CONTRIBUTING.md`, section 8. Ask when you do not understand something. If you cannot understand the code, that is a finding, not your failure. Be specific and stay on the code.

### 9. Keep up with `main`

Others merge while you work. If `main` has moved, bring your branch up to date:

```bash
git fetch origin
git rebase origin/main
git push --force-with-lease
```

This is the one case in which a force-push is normal: your own branch, after a rebase. If git reports conflicts and you are unsure, stop and ask. A wrongly resolved conflict is worse than a late PR.

### 10. Merge

When CI is green and the review is approved, you merge with **Squash and merge** and delete the branch. Then:

```bash
git switch main
git pull
```

and start the next piece.

## Situations you will run into

**You need a change in `common` or `models`.** These are used by every track. Make the change in a separate small PR, get it merged, and then continue on your stage. Do not hide it in a larger PR.

**You need a new table or column.** That is a migration: one per PR, and a merged migration is never edited again. If someone else's migration was merged while yours was open, rebase and give yours the next number.

**You need a new library.** Its own PR, with the licence stated. Libraries under the AGPL are excluded.

**The architecture seems wrong or silent on your case.** Stop and talk to the maintainer. If `ARCH.md` has to change, that happens in its own PR before the code.

**Claude wants to do more than you asked.** Say no. Refactoring nearby code, renaming things or "improving" another module makes the diff larger and the review harder. Note the idea in an issue.

**A test fails and you do not see why.** Do not delete or skip it. Ask.

**Your PR is getting large.** Split it. Two PRs of 200 lines are reviewed faster and better than one of 400.

**You are stuck for more than half a day.** Ask your track owner or the maintainer. A short question is cheaper than a week on the wrong path.

## What you must never do

- Commit or push to `main` directly.
- Merge your own PR without an approval.
- Put secrets, API keys, personal addresses or corpus data into the repository.
- Put anything specific to one corpus or one machine into `src/` or `tests/`.
- Edit a migration that has been merged.
- Change a status marker in `ARCH.md` in a code PR.
