# release-flow

## ADDED Requirements

### Requirement: Gate cost is proportional to irreversibility

| Event | What runs |
|---|---|
| Feature pull request to `develop` | differential format, spelling, build and tests of changed projects and dependents, diff coverage and mutation, trim analysis, integration checks, dependency scans when dependency inputs change, specification validation, domain review and pack without publication |
| After a merge into `develop` | full integration grid across the repository, including dependency scans |
| Release or hotfix pull request to `master` | full promotion grid, including full AOT, UI and end-to-end tests, measured sizes posted on the pull request |
| Tag `v*` on `master` | tag check, tree verification, publication with supported, stable optimisations enabled, and GitHub release |
| Periodic, from `Meta` | source integration grid, ecosystem audit and NuGet release reconciliation |

Nothing costly SHALL be discovered at release time: the pull request to `master`
has already exercised it.

#### Scenario: a broken AOT path is caught before the release
- **GIVEN** a reflection pattern that survives a normal build but breaks WASM AOT
- **WHEN** the pull request to `master` runs
- **THEN** it fails there, not on the release

### Requirement: One branch, one worktree, never reused

Every repository SHALL carry two long-lived branches. `develop` is where feature
work lands. Features SHALL branch from `develop` as `feature/<kebab-slug>` and
merge through squash pull requests. A release SHALL branch from `develop` as
`release/<version>`; a hotfix SHALL branch from `master` as `hotfix/<slug>`.
Release and hotfix branches SHALL merge into `master` and `develop` through
merge-commit pull requests, with a hotfix also merged into any active release
branch to which it applies. Both long-lived branches SHALL preserve those merges;
the signed release tag SHALL name the resulting commit on `master`.
Each working branch uses a dedicated worktree at
`<repo>/.worktrees/<kebab-slug>/`. Creating `master` from `develop` at bootstrap
is the single exception to the pull-request requirement.

A feature branch SHALL retire after its pull request merges. Release and hotfix
branches SHALL retire only after all required merge pull requests complete. No
retired branch may be reused, and its worktree SHALL be removed. Reuse is how an agent inherits stale state and
reports success against code that is no longer there.

One agent SHALL own one pull request, with file scopes disjoint from any concurrent
agent — `src/` **and** `tests/` — so that two agents never contend for the same file.

#### Scenario: a merged branch cannot be picked up again
- **GIVEN** a `feature/*` branch whose pull request has merged
- **WHEN** an agent attempts to commit to it again
- **THEN** the hook refuses and directs it to cut a fresh branch from `develop`

#### Scenario: concurrent agents do not collide
- **GIVEN** two agents working on the same repository
- **WHEN** each is briefed
- **THEN** their file scopes are disjoint, and each has its own worktree

### Requirement: Blocking checks are automated; human approvals are zero

Both long-lived branches SHALL be protected, wherever the owner's plan allows rulesets (`ecosystem-architecture` states the private-repository case), by GitHub Rulesets requiring a pull
request and the status checks, with signed commits and blocked force-push and
deletion, administrators included — without bypass.

- Feature pull requests into `develop` SHALL be squashed; release and hotfix
  pull requests SHALL use merge commits, including their return to `develop`.
  Neither long-lived branch SHALL require linear history.
- `master` SHALL accept merge-commit pull requests only from this repository's
  `release/*` and `hotfix/*` branches. The `promotion-source` check SHALL enforce
  permitted source branches from the base branch's workflow without checking
  out the pull request. The merge method SHALL be enforced or verified at the
  point of integration, including the feature squash and return merges.

- Tags `v*` SHALL be neither updatable nor deletable, by anyone, and SHALL be created
  by repository administrators only. The two are separate rulesets, because a bypass
  applies to a whole ruleset: the administrators' right to create would otherwise be a
  right to move.

Required status checks SHALL be bound to the GitHub Actions integration, since a check
required by name alone is satisfied by any integration posting that name. They SHALL
be the build, static quality, and two automated domain reviewers, each with a defined
assertion, and, for `master` alone, `promotion-source`:

| Reviewer | Asserts |
|---|---|
| `spec-reviewer` | The change implements the OpenSpec delta it claims, and every requirement touched has at least one scenario exercised by a test. |
| `package-api-reviewer` | The `PublicAPI.Unshipped.txt` diff matches the version intent — no removed or changed public member without the `!` commit prefix, the `breaking-change` label and the breaking bump together: a major from 1.0.0 onwards, a minor before. |

The domain reviewers join the required checks when they exist. Until then the required
checks are the build and static quality, the `verify` and `lint` jobs of the
harness, and `promotion-source` on `master`.

Required human approvals SHALL be **zero**, the author being the sole maintainer;
the gate is the machine, not a signature.

#### Scenario: an unreviewed pull request still cannot merge broken code
- **GIVEN** a pull request with no human reviewer
- **WHEN** a domain reviewer check fails
- **THEN** merging is blocked by the ruleset

### Requirement: Versioning is SemVer 2.0.0, carried by the tag

Every package SHALL be versioned according to Semantic Versioning 2.0.0. The version
SHALL be the release tag's, read by MinVer — never written in a file, a project or a
workflow. The tag SHALL be the single source of version truth; no second versioning
mechanism SHALL be added.

Pre-release labels SHALL be `alpha.N`, `beta.N` and `rc.N`, numbered after a dot: the
three labels the NuGet documentation defines, sorted alphabetically in the order of
their stability, with `rc.10` sorting after `rc.2`.

A removed or changed public member SHALL require the `!` commit prefix, the
`breaking-change` label and the breaking bump: a major from 1.0.0 onwards, a minor
before it, where SemVer declares the public API unstable. The authority is the surface
diff defined in `sdk-updates`, not the commit prefix: a mislabelled commit fails its
release check rather than publishing a breaking change as a minor.

1.0.0 SHALL be a deliberate decision, never the consequence of a commit or a diff: an
ADR of the repository declares its public surface stable after the applicable first
capability extraction and compatibility verification are complete, the proposed
version cites it, and the release check SHALL accept 1.0.0 after a 0.x version when, and only when,
that ADR exists — whatever the diff or the commits would otherwise require.

A package with no public API surface — a props/targets package, a template pack —
SHALL take its version from the Conventional Commits since the last tag. `!`, or a
`BREAKING CHANGE` footer, is a breaking change; `feat` a minor one; `fix` and `perf` a
patch; every other type — `chore`, `docs`, `refactor`, `test`, `build`, `ci`, `style`
— has no effect on the version. The strongest effect in the range decides, and a range
with no effect calls for no release.

A proposed release version SHALL cite its evidence — the surface diff, the commits, or
the stability ADR — and the annotated tag's message SHALL carry it. The release
workflow SHALL verify that evidence before it builds and refuse a tag whose version,
stability ADR or message lacks it: this is the release check. A build of an untagged
commit SHALL carry a prerelease version computed from the last tag and the number of
commits since it, its height — `1.2.1-alpha.0.3` three commits after `v1.2.0`,
`1.2.0-rc.1.3` three commits after `v1.2.0-rc.1` — and is never published.

#### Scenario: a breaking change cannot ship as a patch
- **GIVEN** a pull request removing a public member
- **WHEN** `package-api-reviewer` compares `PublicAPI.Unshipped.txt`
- **THEN** it fails unless the commit carries `!`, the issue carries
  `breaking-change` and the proposed version is the breaking bump: a major from 1.0.0
  onwards, a minor before it, so `0.4.2` becomes `0.5.0`

#### Scenario: 1.0.0 needs the stability ADR
- **GIVEN** a proposed `1.0.0` after `0.9.0`, and no ADR declaring the surface stable
- **WHEN** the release check runs
- **THEN** it refuses the tag, and accepts it once the ADR exists

#### Scenario: a package with no public API takes its version from the commits
- **GIVEN** a props/targets package whose commits since the last tag are `docs` and `fix`
- **WHEN** its version is proposed
- **THEN** the version is a patch, and a range of `chore` commits alone calls for no
  release

#### Scenario: a pull request into master from a feature branch is refused
- **GIVEN** a pull request into `master` whose source is a `feature/` branch
- **WHEN** `promotion-source` runs
- **THEN** it fails

#### Scenario: a release and a hotfix may reach master
- **GIVEN** a pull request into `master` whose source is a `release/` or `hotfix/` branch
  of this repository
- **WHEN** `promotion-source` runs
- **THEN** it passes

### Requirement: Issue templates make triage possible

Each repository SHALL carry `.github/ISSUE_TEMPLATE/` with forms for `bug`,
`feature` and `chore`, delivered by the template. Each form SHALL require the
information triage needs — expected versus observed behaviour, affected target
frameworks and platforms, and for a behavioural change the linked OpenSpec proposal.

Each form SHALL apply `needs-triage` and its type label automatically, so that an
issue never enters the queue unlabelled.

#### Scenario: an issue arrives already typed
- **GIVEN** a bug reported through the form
- **WHEN** it is created
- **THEN** it carries `needs-triage` and `fix`, and names the affected target framework

### Requirement: No CODEOWNERS file

Required human approvals are zero and the author is the sole maintainer, so a
`CODEOWNERS` file would request review from the person opening the pull request and
add a permanently unsatisfiable entry to the ruleset. It SHALL NOT be created.

Should the ecosystem gain a second maintainer, that decision SHALL be revisited by
an ADR rather than by adding the file silently.

#### Scenario: the absence is deliberate, not forgotten
- **GIVEN** the ecosystem audit checking repository conventions
- **WHEN** it finds no `CODEOWNERS`
- **THEN** it passes, because the ADR records the absence as a decision

### Requirement: A release is a signed tag on master, and the tag publishes

A repository administrator SHALL cut a pre-release or a release by pushing a signed,
annotated tag
`vMAJOR.MINOR.PATCH`, optionally `-alpha.N`, `-beta.N` or `-rc.N`, on a commit of
`master`. The push SHALL publish, directly: no bot creates the tag, the release or hotfix branch has passed its full promotion
pull request, and no draft awaits a second gesture.

The irreversibility of a push to nuget.org is accepted and bounded instead:

- the costly checks run on the promotion pull request into `master`, before any tag
  can name its commit;
- before anything is built, the release workflow SHALL refuse a tag outside that form,
  a lightweight tag, a tag whose signature GitHub does not verify, and a tag on a commit that `master` does not contain;
- tags cannot be moved or deleted, and only administrators create them;
- every package SHALL carry exactly the tag's version, read from the version its
  manifest declares rather than from its file name, checked before the credential is
  requested.

The source tag event SHALL start the repository's own trusted-publishing workflow.
The workflow SHALL validate the signed tag, its ancestry on `master`, and the
package manifest identifiers and versions before requesting a NuGet credential.
The OIDC acceptance canary SHALL verify the actual forge and registry policies,
including how a tag event reaches publication.

Release notes SHALL be the GitHub release's, generated from the pull requests
between two tags.

#### Scenario: a tag on unpromoted work publishes nothing
- **GIVEN** a signed tag on a commit of `develop` that `master` does not contain
- **WHEN** the release workflow runs
- **THEN** it fails before building, naming the tag, and nothing is published

#### Scenario: a lightweight tag publishes nothing
- **GIVEN** a tag created without `--annotate`
- **WHEN** the release workflow runs
- **THEN** it fails before building, because a lightweight tag carries no signature

### Requirement: Publication cascades in topological waves

`Meta` SHALL periodically reconcile NuGet's published package versions with the
ecosystem dependency graph and the versions declared by each consumer. Once a
new version is restorable, it SHALL open the necessary bump pull requests in the
next topological wave. Each consumer SHALL regenerate its own lock files and
pass its checks before publishing, and only its transitive dependents SHALL
wait for that publication. Independent branches of the graph can progress.

Reconciliation SHALL reconstruct progress from NuGet, the dependency graph,
consumer manifests and pull-request facts. It SHALL correlate work using durable
pull-request metadata naming the upstream package and version, deduplicate
repeated observations and existing pull requests, serialize conflicting changes
to a consumer and never downgrade an already newer dependency. It SHALL recover
partial failures without reopening completed work or losing pending work; failed
nodes and their blocked dependents SHALL be reported with the reason. No
cross-repository dispatch is required.

#### Scenario: independent dependency branches progress
- **GIVEN** two new upstream versions, one with an unsuccessful consumer bump
- **WHEN** reconciliation runs again
- **THEN** the unsuccessful branch and its downstream dependents remain pending
- **AND** ready independent branches continue without duplicate pull requests

### Requirement: Lock files are regenerated by the consumer

The consumer repository SHALL regenerate its lock files with
`dotnet restore --force-evaluate` whenever an automated or manual dependency
change requires it. The regenerated lock files belong to the same bump pull
request. The full locked-mode build SHALL check that they match the manifests.

Before enabling automatic writes, a scratch-repository canary SHALL demonstrate
that the selected automation identity can create and update the bump, the push
triggers the necessary checks, and protected branches are respected. Trigger
behaviour SHALL be measured on the actual token type and configuration.

#### Scenario: a dependency bump converges on its own
- **GIVEN** a dependency update pull request in a consumer repository
- **WHEN** that consumer regenerates its lock files
- **THEN** the manifests and lock files agree and the locked-mode build passes

### Requirement: The triage state machine is enforceable

Fourteen labels SHALL exist identically in every repository, created at bootstrap:
five triage states (`needs-triage`, `needs-info`, `ready-for-agent`,
`ready-for-human`, `wontfix`), seven types aligned with Conventional Commits (`feat`, `fix`, `perf`, `docs`, `chore`, `refactor`, `test`), and
`breaking-change`, plus `blocked`.

A workflow SHALL refuse `ready-for-agent` on an issue that does not carry exactly
one type label. `breaking-change` SHALL require the `!` commit prefix and a
migration section in the pull request, verified by a check.

No priority labels: priority is expressed by order in the aggregated board in `Meta`.

#### Scenario: an untyped issue cannot enter the agent queue
- **GIVEN** an issue with no type label
- **WHEN** `ready-for-agent` is applied
- **THEN** the workflow removes it and comments why

### Requirement: Applications publish through every channel open to them

On release, every demonstration application SHALL be published through **every
channel open to it**. Three exist, and not all three are open to every head:

| Channel | Applies to |
|---|---|
| Public stores | .NET Android and .NET iOS heads, MAUI heads |
| GitHub Release artifacts | every application, without exception |
| Test channels — TestFlight, Play internal testing | every application a store accepts |

**Neither Xamarin head can reach a public store, and both are published through
release artifacts only.**

- **Xamarin.iOS** — Apple has required Xcode 16 and the iOS 18 SDK for submission
  since 24 April 2025, and the frozen chain builds with Xcode 15.4.
- **Xamarin.Android** — Google Play has required target API 36 for new apps and
  updates since 31 August 2026, and apps below target API 35 are already hidden from
  new users on recent devices. Xamarin.Android's last supported target is API 34.

Both artefacts SHALL be signed for ad-hoc distribution, and each `README.md` SHALL
state the store limitation with its date and its cause. The limitation is part of
what the frozen chain demonstrates: it is named, dated and sourced, not hidden.

The WASM demonstrations SHALL additionally be published to GitHub Pages.
The `Rest` and `Blazor` Server demonstrations SHALL be deployed initially to
shared server hosting. The deferred `Navigation` Server demonstration SHALL
use the same hosting when its capability is accepted. Public demonstrations
SHALL NOT expose or consume owner credentials. Demonstrations requiring real
services SHALL use credentials supplied by the visitor; fake demonstrations in
the upper layers SHALL not require a credential. `Meta` SHALL link the deployed
applications from the gallery.

#### Scenario: neither Xamarin head is offered to a store
- **GIVEN** the release workflows of the `iOS` and `Android` repositories
- **WHEN** they process their Xamarin heads
- **THEN** each produces a signed artifact attached to the GitHub Release
- **AND** neither attempts a store submission
- **AND** a check fails the workflow if a store upload step is ever added to a
  Xamarin head

### Requirement: Publication carries no long-lived credential

Packages SHALL be published through nuget.org **trusted publishing**: the release job
requests a short-lived OIDC token from the forge, nuget.org validates it against a
policy naming the repository and the workflow file, and returns an API key valid for one
hour.

No long-lived **registry** credential SHALL exist: no registry key in a repository secret, a
configuration file, a developer machine or a runner image. The short-lived key the
exchange returns lives in the publishing job's environment for the duration of that job,
is never written to a file, and is never passed to a step that does not push.

Each publishing repository SHALL use its own trusted-publishing OIDC workflow.
Before a binding publishes, P.1 and P.2 SHALL establish whether redistribution
of the native SDK in NuGet is licensed and technically feasible. The default
target is a binding package that excludes the licensed native artifact and
acquires it separately.
A registry policy SHALL be registered per publishing repository, scoped to only
its authorized package identifiers. The acceptance canary SHALL establish that
the policy configuration supports the planned package topology without broadening
authorization or introducing a long-lived registry credential. The policy arrangement SHALL be settled from
observed registry capabilities before claiming support for the entire ecosystem.

The ecosystem SHALL use a free GitHub organization and a scoped GitHub App
operated through the protected `Meta` reconciliation workflow for automated
dependency propagation. Its permissions SHALL cover only the required
cross-repository operations. The canary SHALL establish that the real App
installation, token and protected workflow can open and update the bump pull
requests and trigger their required checks.

The token SHALL be exchanged immediately before the push. It is valid for one hour, and a
job that builds first and requests the key at its start would lose it between the pack
and the push.

The protected reconciliation workflow SHALL obtain a short-lived GitHub App
installation token through workload federation, without a permanent private key.
The canary SHALL verify the required permissions, trust constraints and token
lifetime.

#### Scenario: no repository holds a publishing credential
- **GIVEN** any repository of the ecosystem
- **WHEN** its secrets are listed
- **THEN** none of them is a package-registry key

#### Scenario: a compromised repository cannot reach another's packages
- **GIVEN** a repository attempting to publish another repository's package
- **WHEN** it requests a publishing token and attempts to push that identifier
- **THEN** the registry refuses the unauthorized package

#### Scenario: a release published from an unregistered repository fails
- **GIVEN** a repository without a trusted publishing policy
- **WHEN** its release workflow requests a key
- **THEN** the exchange is refused and nothing is published

### Requirement: The version is written once, read everywhere

The version SHALL exist in one place, the tag, and MinVer SHALL compute it from the tags
in an IDE, in the packaging verb and in the release workflow alike. No file, project,
command line or workflow SHALL carry a version of its own: a second source of version
truth is the one that goes stale, and it goes stale silently.

A package built outside a release SHALL carry a prerelease suffix, so that a continuous
integration artefact cannot be mistaken for a released version.

#### Scenario: a continuous integration build is not a release
- **GIVEN** a build of `develop` three commits after `v1.2.0`
- **WHEN** it packs
- **THEN** the version is `1.2.1-alpha.0.3`, and nothing is pushed

### Requirement: A repository's forge settings are part of its bootstrap

A repository is not provisioned when its files are committed: settings that live only in
the forge decide whether its own workflows can run. They SHALL be applied when the
repository is created, by the same automated step that creates it, and SHALL be verified
by the ecosystem audit — a setting applied by hand once is a setting that differs on the
last repository.

At minimum:

- **Default workflow permissions SHALL remain read-only.** A job that needs more declares
  it, per job, in the workflow.
- **The default repository workflow token SHALL NOT create or approve pull requests.** No workflow of the harness
  opens one since releases became tags, and GitHub exposes creation and approval as
  **one** switch — the repository's `can_approve_pull_request_reviews` workflow
  permission — so the invariant is that field set to `false`, and the audit SHALL check
  that exact field. The switch governs the repository's `GITHUB_TOKEN` only. The
  cascade opens its bump pull requests in other repositories, which no repository's
  `GITHUB_TOKEN` can reach whatever this switch says; the cascade SHALL write through the scoped GitHub App from the protected
  Meta workflow, following the acceptance canary.
- Before the first conforming alpha, the publishing repository SHALL be public
  and protected. Its `release` environment SHALL admit signed `v*` tags only,
  enforced together with the release workflow's tag check. The trusted-publishing
  policy SHALL match the authorized workflow identity established by the OIDC
  acceptance canary.
- Under the same condition, **the rulesets of `Blocking checks are automated` SHALL be
  applied** — both
  long-lived branches, the immutable release tags, and their creation by administrators.
- **Copilot SHALL review every push** to a pull request into either long-lived branch
  where the plan supports the rule. Until a repository is public, unavailable
  forge review controls SHALL be recorded as not applicable and the local review
  verdict SHALL cover their intended checks.

The provisioning step is `scripts/_provision-forge.sh`, delivered by the template and
idempotent.

The audit SHALL report a repository whose forge settings diverge from these, except
controls that cannot apply before first conforming alpha and are recorded as
not applicable with local verification evidence, in the same
way it reports harness drift: the settings are part of the harness, they simply do not
live in the tree.

#### Scenario: a freshly created repository can only publish from a release tag
- **GIVEN** a provisioned publishing repository
- **WHEN** a job naming the `release` environment runs from `develop`
- **THEN** deployment is refused, and the default token stays read-only

#### Scenario: a pull request is reviewed by Copilot on every push
- **GIVEN** a repository provisioned with the `copilot_code_review` rule
- **WHEN** a commit is pushed to a pull request into `develop`
- **THEN** Copilot reviews it without anyone requesting the review

#### Scenario: a hand-edited setting is reported
- **GIVEN** a repository whose workflow permissions were widened by hand
- **WHEN** the ecosystem audit runs
- **THEN** it reports that repository and the setting that diverges

#### Scenario: a repository whose workflows may approve pull requests is reported
- **GIVEN** a repository whose `can_approve_pull_request_reviews` workflow permission is
  `true`
- **WHEN** the ecosystem audit runs
- **THEN** it reports the repository, naming that field
