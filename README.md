# Git Practice: Advanced Branching and History

A practice repository for rebasing, merging, cherry-picking and cleaning up commit history.

## Objectives

1. Rebase a feature branch and compare the result with a merge.
2. Move a single commit between branches with `git cherry-pick`.
3. Squash and reorder commits with `git rebase -i`.

## Branches

| Branch | Purpose |
|---|---|
| `main` | Base branch, including the cherry-picked fix |
| `feature` | Adds the login and logout files |
| `merge-demo` | `feature` merged into `main`, with a merge commit |
| `rebase-demo` | `feature` rebased onto `main`, with a linear history |
| `hotfix` | A crash fix and a debug commit; only the fix goes to `main` |
| `messy-before` | Commit history before cleanup |
| `messy` | Commit history after squashing and reordering |

## Key Commands

```bash
git merge feature                # combine branches, keeping the fork
git rebase main                  # replay commits on top of main
git cherry-pick <commit>         # copy one commit to the current branch
git rebase -i main               # squash, reorder or edit commits
git log --oneline --graph --all  # view the history of all branches
```

## Merge vs. Rebase

| | Merge | Rebase |
|---|---|---|
| History | Keeps the branch structure | Creates a straight line |
| Commit hashes | Originals unchanged | Replayed commits get new hashes |
| Typical use | Shared branches | Your own local branches |

## Recovering from Mistakes

- Resolve a conflict, run `git add <file>`, then `git rebase --continue` or `git cherry-pick --continue`.
- Cancel an operation in progress with `git rebase --abort` or `git cherry-pick --abort`.
- Find an earlier state with `git reflog`.
