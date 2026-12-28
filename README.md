# Week 6 - Advanced Git Branching & History

Hands-on Git lab completed inside this folder. The repository is self-contained, has no remote, and keeps every before/after state reachable through branches and tags.

## What Was Practiced

| Exercise | Git feature | Where to inspect it |
| --- | --- | --- |
| Rebase a feature branch and compare it with merging | `git rebase`, `git merge --ff-only`, `git merge --no-ff` | `feature/rebase-greeting`, `feature/merge-pricing`, tag `archive/pre-rebase-greeting` |
| Move one commit between branches | `git cherry-pick` | `feature/cherry-source` -> `release-1.0` |
| Clean up messy commits | `git rebase -i` with `squash`, `fixup`, and reordering | `archive/messy-calculator` (before) -> `feature/calculator` (after) |

All commits are local. No remote was added and nothing was pushed.

## Final Branch Map

| Ref | Tip | Purpose |
| --- | --- | --- |
| `main` | `1216cdd` plus this report commit | Integrated, cleaned history for all three exercises |
| `feature/rebase-greeting` | `bfb01db` | Rebased greeting feature; fast-forwarded into `main` |
| `feature/merge-pricing` | `cd5428e` | Pricing feature integrated with a true merge commit |
| `feature/cherry-source` | `c8d2247` | Source branch with one useful fix and one experimental commit |
| `release-1.0` | `25648fc` | Target branch containing only the cherry-picked validation fix |
| `feature/calculator` | `1216cdd` | Cleaned calculator history after interactive rebase |
| `archive/messy-calculator` | `14e372a` | Original seven-commit calculator history before cleanup |
| tag `archive/pre-rebase-greeting` | `bd472ca` | Original greeting tip before the rebase |

## 1. Rebase vs. Merge

### A. Rebasing a feature branch

`feature/rebase-greeting` started at the initial commit (`e155214`) and added two commits:

```text
bc8fa25 feat(greetings): add morning greeting
bd472ca feat(greetings): add evening greeting
```

While the feature was in progress, `main` moved ahead with `7dc8055 chore: add package version metadata`. The graph before rebasing was:

```text
* 7dc8055 (main) chore: add package version metadata
| * bd472ca (feature/rebase-greeting, tag: archive/pre-rebase-greeting) feat(greetings): add evening greeting
| * bc8fa25 feat(greetings): add morning greeting
|/
* e155214 chore: initialize Week 6 Git lab
```

Commands used:

```bash
git switch feature/rebase-greeting
git rebase main
```

The two commits were replayed on top of the new `main`. Rebase created new commits with new hashes:

| Original commit | Rebased commit | Subject |
| --- | --- | --- |
| `bc8fa25` | `6824812` | `feat(greetings): add morning greeting` |
| `bd472ca` | `bfb01db` | `feat(greetings): add evening greeting` |

`main` was then fast-forwarded with `git merge --ff-only feature/rebase-greeting`, so no merge commit was created:

```text
* bfb01db (main, feature/rebase-greeting) feat(greetings): add evening greeting
* 6824812 feat(greetings): add morning greeting
* 7dc8055 chore: add package version metadata
* e155214 chore: initialize Week 6 Git lab
```

The old tip is still available at tag `archive/pre-rebase-greeting` (`bd472ca`) for comparison.

### B. Merging a diverged feature branch

Next, `feature/merge-pricing` was created from the updated `main` and received two commits:

```text
a0ee019 feat(pricing): add bulk discount helper
cd5428e test(pricing): cover bulk discount threshold
```

In parallel, `main` gained `f0992ed docs: add contributing guide`. The branches had diverged, so the feature was integrated with:

```bash
git switch main
git merge --no-ff feature/merge-pricing -m "merge: integrate pricing feature"
```

This created merge commit `9fc8850` with two parents:

```text
9fc8850 merge: integrate pricing feature
  parent 1: f0992ed docs: add contributing guide          (main before merge)
  parent 2: cd5428e test(pricing): cover bulk discount threshold (feature tip)
```

Resulting topology:

```text
*   9fc8850 (main) merge: integrate pricing feature
|\
| * cd5428e (feature/merge-pricing) test(pricing): cover bulk discount threshold
| * a0ee019 feat(pricing): add bulk discount helper
* | f0992ed docs: add contributing guide
|/
* bfb01db (feature/rebase-greeting) feat(greetings): add evening greeting
```

`--no-ff` was used deliberately so the merge commit and the feature branch shape remain visible. There were no conflicts in either exercise because the concurrent commits changed different files.

### C. Comparison

| Aspect | Rebase (`feature/rebase-greeting`) | Merge (`feature/merge-pricing`) |
| --- | --- | --- |
| Result on `main` | Linear history | Divergent history joined by a merge commit |
| Merge commit created? | No; `main` was fast-forwarded | Yes; `9fc8850` has two parents |
| Commit identity | Rewritten: new hashes (`bc8fa25` -> `6824812`, `bd472ca` -> `bfb01db`) | Original feature commits keep their hashes (`a0ee019`, `cd5428e`) |
| Branch context preserved? | No; the old tip was archived with a tag because it is no longer part of `main` | Yes; the side branch and merge point are visible in the graph |
| Best for | Local feature branches that need a clean, linear history before sharing | Shared branches where preserving when/how work was integrated matters |
| Risk | Rewrites history; avoid rebasing commits others already use | Adds merge commits and can make history less linear |
| Evidence | `git log --oneline --graph main`, `git show archive/pre-rebase-greeting` | `git rev-list --parents -n 1 9fc8850` |

## 2. Cherry-Pick a Single Commit

`feature/cherry-source` was branched from `main` at `9fc8850` and contains two commits:

```text
c8d2247 experiment: add debug trace helper
c42ec8a fix(validation): reject blank and spaced usernames
```

The top commit adds experimental tracing code that should not ship. Only the useful validation fix was needed on `release-1.0`, so that branch was created from `main` and received a single cherry-pick:

```bash
git switch -c release-1.0 main
git cherry-pick c42ec8a
# [release-1.0 25648fc] fix(validation): reject blank and spaced usernames
```

| Item | Source | Release branch |
| --- | --- | --- |
| Commit | `c42ec8a` on `feature/cherry-source` | `25648fc` on `release-1.0` |
| Parent | `9fc8850` | `9fc8850` |
| Files added | `src/validation.py`, `tests/test_validation.py` | `src/validation.py`, `tests/test_validation.py` |
| `src/debug_trace.py` present? | Yes, from `c8d2247` | No |
| Patch ID | `89841142f6a8d2806e2bd2cece8be4cd8b49af92` | `89841142f6a8d2806e2bd2cece8be4cd8b49af92` |

Verification:

```bash
git show --stat 25648fc
git diff c42ec8a~1 c42ec8a | git patch-id --stable
git diff 25648fc~1 25648fc | git patch-id --stable
py -3 -m unittest tests.test_validation -v   # on release-1.0: 3 tests pass
```

Key point: `cherry-pick` copies the change into a new commit. The original `c42ec8a` remains on `feature/cherry-source`, while `release-1.0` gets the equivalent change under new hash `25648fc` without `c8d2247`.

## 3. Interactive Rebase Cleanup

`feature/calculator` originally had seven noisy commits:

```text
14e372a wip: add tests for division
2775e4e wip: add tests for basic operations
3f8c0a4 wip: add division
582de1d wip: add multiplication
978a42a oops: fix typo in calculator docstring
bdb32cc wip: add subtraction
4d04f33 wip: start calculator
```

Before rewriting, `archive/messy-calculator` was created at `14e372a` to preserve the original state. The interactive rebase started with:

```bash
git switch feature/calculator
git rebase -i 9fc8850
```

The todo list was edited to reorder commits and fold them into two logical commits:

```text
pick  4d04f33 wip: start calculator
fixup bdb32cc wip: add subtraction
fixup 582de1d wip: add multiplication
squash 978a42a oops: fix typo in calculator docstring
fixup 2775e4e wip: add tests for basic operations
pick  3f8c0a4 wip: add division
squash 14e372a wip: add tests for division
```

Because this was run from a non-interactive shell, `GIT_SEQUENCE_EDITOR` supplied the todo list and `GIT_EDITOR` accepted Git's automatic squash messages. `exec git commit --amend -F ...` steps then replaced the WIP messages with the final messages. The resulting history is:

```text
* 1216cdd (main, feature/calculator) feat(calculator): add divide with zero check
* 71184d4 feat(calculator): add add, subtract, and multiply
*   9fc8850 merge: integrate pricing feature
```

What changed:

- The typo-fix commit was moved after the multiplication commit and squashed into it.
- The basic-operation tests were moved before the division commit and folded into the basic arithmetic commit.
- The division tests were squashed into the division commit.
- Seven WIP commits became two focused commits with clean messages and logically grouped changes.
- The final tree is byte-for-byte identical to the archived messy branch: both have tree `f53540a997de3026675f75e5ccf4fcbd1ac16ff5`.
- All 8 tests passed both before and after the cleanup.

`feature/calculator` was then fast-forwarded into `main`:

```bash
git switch main
git merge --ff-only feature/calculator
```

## History After the Three Exercises

Before this README report commit was added, the full graph was:

```text
* 1216cdd (HEAD -> main, feature/calculator) feat(calculator): add divide with zero check
* 71184d4 feat(calculator): add add, subtract, and multiply
| * 14e372a (archive/messy-calculator) wip: add tests for division
| * 2775e4e wip: add tests for basic operations
| * 3f8c0a4 wip: add division
| * 582de1d wip: add multiplication
| * 978a42a oops: fix typo in calculator docstring
| * bdb32cc wip: add subtraction
| * 4d04f33 wip: start calculator
|/
| * 25648fc (release-1.0) fix(validation): reject blank and spaced usernames
|/
| * c8d2247 (feature/cherry-source) experiment: add debug trace helper
| * c42ec8a fix(validation): reject blank and spaced usernames
|/
*   9fc8850 merge: integrate pricing feature
|\
| * cd5428e (feature/merge-pricing) test(pricing): cover bulk discount threshold
| * a0ee019 feat(pricing): add bulk discount helper
* | f0992ed docs: add contributing guide
|/
* bfb01db (feature/rebase-greeting) feat(greetings): add evening greeting
* 6824812 feat(greetings): add morning greeting
* 7dc8055 chore: add package version metadata
| * bd472ca (tag: archive/pre-rebase-greeting) feat(greetings): add evening greeting
| * bc8fa25 feat(greetings): add morning greeting
|/
* e155214 chore: initialize Week 6 Git lab
```

## Source Layout

```text
Week 6/
|-- README.md                  <- this lab report
|-- CONTRIBUTING.md
|-- src/
|   |-- __init__.py
|   |-- calculator.py          <- cleaned up with interactive rebase
|   |-- debug_trace.py         <- only on feature/cherry-source
|   |-- greetings.py           <- rebase exercise
|   |-- pricing.py             <- merge exercise
|   `-- validation.py          <- only on feature/cherry-source and release-1.0
`-- tests/
    |-- test_calculator.py
    |-- test_division.py
    |-- test_pricing.py
    `-- test_validation.py     <- only on feature/cherry-source and release-1.0
```

## Useful Verification Commands

```bash
# Overall state and graph
git status
git branch -vv
git log --oneline --decorate --graph --all

# Rebase evidence: new hashes on main, old tip in the archive tag
git log --oneline --decorate --graph main
git show --stat archive/pre-rebase-greeting

# Merge evidence: two parents on the merge commit
git rev-list --parents -n 1 9fc8850
git show --stat 9fc8850

# Cherry-pick evidence: matching patch, different commit hash, no debug helper
git show --stat c42ec8a
git show --stat 25648fc
git ls-tree -r --name-only release-1.0

# Interactive rebase evidence: old history archived, same tree, clean new history
git log --oneline archive/messy-calculator -n 8
git log --oneline main -n 6
git rev-parse archive/messy-calculator^{tree}
git rev-parse feature/calculator^{tree}

# Tests on main (8 tests)
py -3 -m unittest discover -s tests -v

# Tests for the cherry-picked fix
git switch release-1.0
py -3 -m unittest tests.test_validation -v
git switch main
```

## Takeaways

1. Rebase produces a linear history with new commit hashes; merge preserves the real branch topology and adds a merge commit when `--no-ff` is used or histories have diverged.
2. `git cherry-pick` is ideal for copying one focused commit to another branch without bringing unrelated commits with it.
3. Interactive rebase turns a messy WIP trail into a reviewable story. Always keep a backup branch or tag until the rewritten history has been verified.
4. Never rewrite commits that other people already depend on unless the team has agreed to it.
