# VCS

## Platform

- Platform: GitHub, currently `Rinzler78/Here.Sdk.Meta`; approved target is a free organization, with migration pending. Use `gh`.

## Branches

- `master` receives release and hotfix merges and carries (pre-)releases. `develop` is where feature work lands.
- Work happens on `feature/<kebab-slug>` cut from `develop`, in `.worktrees/<kebab-slug>/`. A branch is never reused.
- `release/*` branches start from `develop` and merge into `master` and back into `develop`. `hotfix/*` starts from `master` and merges back into the integration lineage. Features squash; releases and hotfixes use merge commits, all through pull requests.

## Commits

- Conventional Commits, as in the history: `feat`, `fix`, `docs`, `chore`, `spec`.
- Commits are signed with the SSH key registered as a signing key. GitHub blocks an unsigned pull request.
- Agent names never appear in commits or pull requests.

## Pull requests

- Every change to `develop` or `master` goes through a pull request, submodule bumps and promotions included.
- Merge only at zero review findings, local and GitHub. Post the review verdict as a comment, then merge, pull and clean up.
- A release is a signed tag on `master`, and the tag publishes.

## Agent may

- Commit after each finished task, signed.
- Push a feature branch and open a pull request. Never commit or push directly to `develop` or `master`.
