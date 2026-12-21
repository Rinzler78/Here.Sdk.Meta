# Runbook — publishing a repository to nuget.org

The procedure, and the reasons behind each step, for giving one repository of the
ecosystem the ability to publish its packages. It was first carried out on
`Rinzler78.Toolkit` on 2026-09-24 with Release Please, and moved to tag-driven releases
on 2026-09-26; every trap below was met there.

Publication uses nuget.org trusted publishing over GitHub OIDC: **no long-lived key
exists** — not in a repository secret, not on a machine. The only key is the one the
exchange returns, valid for one hour, held in the publishing job's environment for the
duration of that job and never written anywhere. Each step below closes a specific way in
which that could go wrong; none of them is optional.

All numbered steps and settings below record the existing Toolkit workflow. The
approved target workflow replaces its conflicting branch, visibility and promotion
settings after the migration pilot. Use the historical steps only for the existing
Toolkit until that migration is validated.

## What the template already provides

A repository generated from `Rinzler78.Templates` arrives with:

- `.github/workflows/release.yml` — triggered by a tag `v*`; checks the tag, verifies the
  tree, asks GitHub for an OIDC token **immediately before the push**, publishes, and
  creates the GitHub release with generated notes;
- `scripts/_release-tag.sh` — refuses a tag outside `vMAJOR.MINOR.PATCH[-(alpha|beta|rc).N]`,
  a lightweight tag, a tag whose signature GitHub does not verify, and a tag on a commit that
  `master` does not contain;
- MinVer, in `Directory.Packages.props` — the version comes from the tags alone;
- `scripts/publish.sh` — refuses any package whose version differs from
  `--expect`, the tag's version; the release workflow runs that check on its
  own, before it requests the credential;
- `scripts/_provision-forge.sh` — every forge setting below, except those marked *pending*, idempotent.

Nothing in the tree needs editing. Everything below lives outside it.

## Step 1 — sign commits in the clone

The rulesets require signed commits, and GitHub refuses to merge a pull request carrying
an unsigned one — `mergeStateStatus: BLOCKED`, with `--admin` as the only suggestion,
which the rulesets do not honour. The key is `~/.ssh/Rinzler78-GitHub.pub`, registered on
the account as a *signing* key. Per clone, before the first commit:

```bash
git config gpg.format ssh
git config user.signingkey ~/.ssh/Rinzler78-GitHub.pub
git config commit.gpgsign true
git config tag.gpgsign true
```

## Step 2 — the `master` branch

A repository cut from the template has only `develop`. Create `master` from it once:

```bash
git push origin develop:master
```

This is the one direct push the flow allows, and `release-flow` names it: it creates a
branch rather than changing one, before any promotion can exist. From then on `master`
moves only through pull requests from `develop` or a `hotfix/` branch, merged with a merge commit.

## Approved target workflow (migration pending)

The existing Toolkit settings and the release history below describe the current
implementation. The foundation plan now calls for a free GitHub organization, a
protected Meta workflow using GitHub App workload federation, and a Git Flow
release branch. Validate the new workflow and its permissions in a scratch
repository before changing existing repository ownership or release policies.

- Features squash into `develop`; `release/*` and `hotfix/*` use merge commits into
  `master` and back into the appropriate integration branches. `develop` must allow
  those merge commits, so its linear-history rule is replaced by source-aware merge
  policy enforcement. The signed tag still belongs to `master`.
- Private repositories may be prepared without publishing. Make each public and
  verify its protections before its first alpha release.
- The NuGet policy binds the repository and owner IDs. After transfer, re-register
  or verify each scope against the organization owner and the repository ID, and
  confirm trusted publishing in an isolated canary before a real package release.
- Meta polls NuGet and reconciles dependency changes using a short-lived GitHub App
  installation token obtained through OIDC. Consumers regenerate their lockfiles.
  Verify the automated checks, Copilot review billing, and recovery from partial
  publication in the canary before enabling production propagation.

The GitHub policy source is [workload federation for GitHub Apps](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/workload-federation-in-github-apps).

## Step 3 — forge settings

```bash
bash scripts/_provision-forge.sh Rinzler78/<name>
```

It applies, and re-applies without harm. Five items are not yet carried by the script
or the release workflow, and are marked *pending*:

- the Copilot rule (task 1.11a of `001-ecosystem-foundation`), *pending*;
- `promotion-source` (1.11b), *pending*;
- the domain reviewers (1.11), *pending*;
- the release check of a package with a public API surface (1.9), *pending*;
- the not-applicable report on a private repository (1.11a), *pending*.

On the owner's plan, rulesets, environments and Pages exist only on a public repository,
so the script will apply them there and report them not applicable on a private one
(pending, task 1.11a).

The settings:

- a read-only default workflow token that cannot create or approve pull requests;
- the `release` environment, admitting tags `v*` only — any other deployment policy is
  deleted, not merely outnumbered;
- `develop`: pull request, squash only, linear history, signed, `verify` and `lint`
  required and bound to GitHub Actions;
- `master`: pull request, merge commits only, signed, the same checks plus
  `promotion-source` (*pending*) — `promotion.yml`, run from `master`'s own copy through
  `pull_request_target`, refusing any source but this repository's `develop` and its `hotfix/` branches — and no
  linear history, since a promotion keeps `develop`'s history. `master` must carry
  `promotion.yml` before the check is required, or no pull request into it can merge:
  a generated repository will have it from creation;
- Copilot reviewing every push to a pull request into either branch (*pending*);
- tags `v*`: neither updatable nor deletable by anyone, and created by administrators
  only — two rulesets, because a bypass applies to a whole ruleset.

The required checks are `verify` (build and tests) and `lint` (static quality), the jobs
of the harness's `ci.yml`. The domain reviewers `release-flow` also requires,
`spec-reviewer` and `package-api-reviewer`, join them in the script when they exist
(task 1.11 of `001-ecosystem-foundation`). A check the ruleset requires must exist: a repository without that
workflow — `Here.Sdk.Meta` before it carries the CI — would have every
pull request blocked on checks that never run. Provision it once it carries the CI.

**Why the environment is not optional.** A nuget.org policy matches the repository owner,
the repository, the workflow's *file name* and the environment — **never the ref**.
Without an environment, any ref carrying a file named `release.yml` can mint a key, and
the `push: tags` trigger cannot prevent it, because it lives in the very file a branch
could rewrite. GitHub also silently *creates* an unprotected environment the first time a
job names one. On the owner's plan a private repository can hold no environment, so
it publishes no stable version: how it publishes an `alpha.N` is the decision of task
1.12a, and the environment is applied when the repository becomes public.

## Step 4 — the nuget.org policy

nuget.org → profile menu → **Trusted Publishing** → *Create*. One policy per repository.

| Field | Value |
|---|---|
| Policy Name | `<repository> release` |
| Package Owner | `Rinzler78` |
| CI/CD Provider | GitHub Actions |
| Repository Owner | `Rinzler78` |
| Repository | the repository name |
| Workflow File | `release.yml` — the file name only, no path |
| Environment | `release` |
| Scopes | **Push** → *Push new packages and package versions* |
| Unlist or relist | **unchecked** |
| Glob Patterns and Packages | the repository's package identifiers, **exactly**, one per line |

**Exact identifiers, never a namespace glob.** A policy is a grant to whatever workflow
matches it. `Rinzler78.*` on nineteen repositories would let a compromise of any one of
them publish or replace every package of the ecosystem. The field accepts several
identifiers, one per line, so one policy per repository is enough.

**List only what the repository actually packs.** Run `./scripts/package.sh` and read the
file names: a repository's name is not a package identifier. `Rinzler78.Toolkit` packs
`Rinzler78.Build` and `Rinzler78.Templates`, and no `Rinzler78.Toolkit` package exists.

**Push new packages as well as new versions.** A scope limited to existing packages
cannot push a new identifier, and every identifier here is new at its first release.

**Leave unlist unchecked.** The release does not need it, and it is exactly the right a
compromised workflow would use to make a version disappear.

The saved policy is pinned to the **permanent GitHub IDs** of the owner and the
repository, not only to their names: deleting the repository and recreating one with the
same name does not make the policy usable again. A policy on a **private** repository
starts as pending for seven days and becomes inactive if nothing is published in that
window; a public repository's policy is active immediately.

## Step 5 — a release

1. Promote: a pull request from `develop` to `master`, merged with a merge commit. Its
   checks are the costly ones; nothing expensive is discovered after this point.
2. When certain, tag the merge commit and push the tag:

   The tag's message is the version, then the evidence the proposal cited — the
   Conventional Commits since the previous tag, or the surface diff:

   ```bash
   git fetch origin --tags
   # Empty before a repository's first release: the log then covers all history.
   # The last *stable* tag, as the release check reads it: a nearer prerelease tag
   # would narrow the range and drop a deciding commit from the message.
   previous=$(git tag --merged origin/master --list 'v[0-9]*' --sort=-version:refname |
     grep -E '^v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$' | head -n1 || true)
   # Subjects and bodies: a BREAKING CHANGE footer is evidence too.
   { echo v0.2.0; echo; git log --no-merges --format='- %s%n%b' "${previous:+$previous..}origin/master"; } |
     git tag --sign --annotate v0.2.0 --file - origin/master
   git push origin v0.2.0
   ```

   For a version derived from a public API, the evidence is the surface diff: replace
   the `git log` line with
   `git diff "${previous:-$(git hash-object -t tree /dev/null)}" origin/master -- '*PublicAPI.Unshipped.txt'`,
   against the empty tree before the first release. **1.0.0 after a 0.x version** is
   accepted only with an ADR of the repository declaring its public surface stable:
   add that ADR's path to the message; without it the release check refuses 1.0.0.
   For a package with no public API surface, `release.yml` runs
   `scripts/_release-version.sh` right after the tag check: the version must be the one
   the Conventional Commits since the last stable tag require, and the message must
   carry the subject of each deciding commit, which the `git log` line above produces.
   For a package with a surface the version belongs to the surface diff — *pending*:
   no workflow carries that check yet (task 1.9).

   The push publishes, directly. There is no draft and no second gesture: the tag check,
   the immutable tags and the promotion pull request are what bound an irreversible push.
3. The workflow checks the tag, verifies the tree — locked restore, build, test, every
   repository check, pack — then exchanges its OIDC token and pushes. `publish.sh`
   refuses any artefact that does not carry the tag's version: a version pushed to
   nuget.org can never be replaced. A mistaken tag is corrected with a new number.

## The ID prefix reservation

Done once for the whole ecosystem, not per repository. There is no form: the documented
procedure (nuget.org documentation, *ID Prefix Reservation*, "application process") is an
e-mail to NuGet's public account team, `account@nuget.org`, naming the owner display name (`Rinzler78`)
and the prefix (`Rinzler78.*`, private, no delegation), with evidence against the three
acceptance criteria. Send it **from the address registered on the nuget.org account**,
since the team may need to verify the requester's identity.

A reservation protects the prefix against third parties. It grants nothing to a workflow,
and it does not replace the per-repository policy.

## After a release

What a publication looks like, for comparison:

```
==> 2 package(s), all at version 0.1.0
Pushing Rinzler78.Build.0.1.0.nupkg ...      Created   Your package was pushed.
Pushing Rinzler78.Templates.0.1.0.nupkg ...  Created   Your package was pushed.
```

`Created` means accepted, not available. nuget.org validates and indexes asynchronously:
the flat container served both packages about four minutes after the push, the search
index later still. Do not announce a package as available until
`https://api.nuget.org/v3-flatcontainer/<id-lowercase>/index.json` lists the version.

## Traps met on the first repository

| Symptom | Cause | Fix |
|---|---|---|
| A tag created by the workflow publishes nothing | GitHub starts no workflow for events raised with `GITHUB_TOKEN`, except `workflow_dispatch` and `repository_dispatch` | Tags are pushed by a repository administrator, the only role allowed to create them; this is why Release Please was removed |
| A pull request `BLOCKED` although every check is green | The ruleset requires signed commits and the branch carries unsigned ones | Step 1, then `git rebase --force-rebase --gpg-sign origin/develop` and `push --force-with-lease` on the feature branch |
| A rebase merge is refused on a branch requiring signatures | GitHub cannot sign the commits it rewrites | `develop` squashes, `master` merges; rebase is allowed on neither |
| A squashed promotion replays every earlier commit at the next one | Squash leaves the merge base where it was | Promotions are merge commits; `master` carries no linear-history rule |
| A key that pushes new versions but not a new package | Scope limited to existing packages | *Push new packages and package versions* |
| A feature branch could publish | The policy matches the file name, never the ref | The `release` environment, restricted to tags `v*` |
| The `release` environment still admits `master` after re-provisioning | Adding the tag policy left the old branch policy in place | `_provision-forge.sh` deletes every policy other than tags `v*` |
| Administrators could move a release tag | A bypass applies to every rule of its ruleset | Immutability and creation are two rulesets |
| Every release tag refused as lightweight | On a tag push, `actions/checkout` tests the tag by comparing the commit with `git rev-parse refs/tags/<tag>` — the tag object's SHA for an annotated tag — so the test always fails and a second fetch of `+<commit>:refs/tags/<tag>` rewrites it as lightweight (seen in the `v0.1.1` run's log) | `_release-tag.sh` fetches the tag from `origin` before reading it |
| A clone reports itself bare after a commit | A `git init` run from a hook inside a worktree inherits `GIT_DIR` and re-initialises the real repository with `core.bare=true` | Scripts and tests unset every inherited `GIT_*` variable; repair with `git config core.bare false` |

## Record of repositories provisioned

| Repository | Date | Packages in the policy | Forge settings | Policy |
|---|---|---|---|---|
| `Rinzler78.Toolkit` | 2026-09-24 | `Rinzler78.Build`, `Rinzler78.Templates` | `_provision-forge.sh`, 2026-09-26 | active — `0.1.0` published 2026-09-24; `0.1.1`, the first tag-driven release, 2026-09-27 |
