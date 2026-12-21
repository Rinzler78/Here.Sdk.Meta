# sdk-updates

## ADDED Requirements

### Requirement: Upstream releases are detected from a machine-readable feed

A scheduled job in `Meta` SHALL detect a new HERE SDK release by reading the
releases of the public `heremaps/here-sdk-examples` repository through the GitHub
API, against a committed cursor. That repository publishes one dated release per
SDK version — twelve over the last ten months, roughly one every three weeks, some
carrying an `_LTS` suffix — and requires no credential.

The job SHALL open an issue in the affected binding repository naming both versions,
labelled `needs-triage` and `chore`. It SHALL NOT open a branch, a pull request or a
version change: an SDK upgrade is not a dependency bump.

The HERE documentation release notes SHALL be linked from the issue, never parsed.
That site is a single-page application whose Android and iOS release-note URLs
return byte-identical documents; a scraper against it would break silently.

The JavaScript column SHALL be checked separately. It versions independently, is
served from `js.api.here.com`, and is absent both from that repository and from the
npm registry, where `@here/maps-api-for-javascript` returns 404.

#### Scenario: a new release is surfaced, not applied
- **GIVEN** HERE publishes a new SDK version and the examples repository tags it
- **WHEN** the scheduled job runs
- **THEN** it opens an issue in the affected binding repository naming both versions
- **AND** no branch, no pull request and no version change is produced automatically

#### Scenario: the release notes are not scraped
- **GIVEN** the HERE documentation site changes its markup
- **WHEN** the detection job runs
- **THEN** it is unaffected, because it reads the GitHub API and only links the notes

### Requirement: The three columns are pinned independently, by decoupling

Each binding repository SHALL pin the exact upstream artefact it projects — the
Android AAR version, the iOS `.xcframework` version, the HERE Maps API for
JavaScript version — in a single committed manifest, never resolved as a floating
range. Each native column SHALL hold separate modern and frozen-generation HERE
Explore SDK pins, documenting which exact SDK/toolchain combinations are
supported, so a modern upgrade does not force a legacy change.

The three columns SHALL be pinned independently so that no column can block another.
This is a decoupling decision, not an observation about HERE's release cadence: the
examples repository tags a **single** version covering Android, iOS and Flutter
together, so the two native columns are in fact released in lockstep. Only the
JavaScript column versions on its own rhythm.

#### Scenario: one column upgrades while another does not
- **GIVEN** a proposal raising the Android AAR
- **WHEN** it merges
- **THEN** the iOS and JavaScript pins are untouched, and neither column rebuilds

### Requirement: Native SDK acquisition and packaging are proved before binding design

P.1 SHALL establish repeatable licensed acquisition for each pinned Android and
iOS Explore SDK. Android SHALL use the official authenticated HERE Artifactory
Maven repository documented in the [Android integration guide](https://docs.here.com/here-sdk/docs/android-integrate-here-sdk).
The [iOS integration guide](https://docs.here.com/here-sdk/docs/ios-integrate-here-sdk)
describes portal retrieval. Non-interactive iOS acquisition SHALL remain unverified
until P.1 demonstrates a supported authenticated flow or identifies a reproducible
licensed archive alternative. No undocumented portal endpoint is assumed.

The target package SHALL contain the managed projection without the native HERE
binary, subject to P.1 establishing that this is legal and technically viable.
Acquisition SHALL verify the committed hash and cache the native SDK artefacts in
an authorised local or private cache. A direct or transitive NuGet consumer SHALL
obtain the matching artefact for native linking and publication of its final
application. Missing entitlement or a checksum mismatch SHALL fail with actionable
instructions. No acquisition credentials or licensed cache content enter the package.

#### Scenario: a direct and indirect consumer both link the SDK
- **GIVEN** a pinned SDK archive and eligible consumer entitlement
- **WHEN** a cold-cache build of direct and transitive consumers runs and is repeated offline with a warm cache
- **THEN** both obtain a hash-verified matching native SDK and link successfully
- **AND** the inspected target NuGet package omits the native binary, if P.1 establishes that design

### Requirement: Explore projection is exhaustive for each exact realised SDK version

The binding baseline SHALL enumerate the public HERE Explore SDK surface for each
exact pinned modern and legacy version. Before stable publication, every member
SHALL be projected or have a recorded justified exclusion, and the coverage check
SHALL compare the managed projection against that baseline. Paid Navigate APIs,
offline maps and HERE-native positioning are excluded from ecosystem scope.

For Android, the `api.xml` produced by the binding generator SHALL be committed as
a baseline. For JavaScript the baseline SHALL be compiled from the documentation
and release notes of its exact pinned version, with the method and limitations
recorded. For iOS the public interface and chosen interop mechanism SHALL first be
established by P.2. HERE's [iOS key concepts](https://docs.here.com/here-sdk/docs/ios-key-concepts)
explain that its Swift API is not directly accessible through Objective-C. The
spike SHALL compare a Swift bridge exposing Objective-C-compatible or C entry
points with modern .NET Swift ABI interop, checking map views, lifecycle, callbacks,
cancellation where supported, and native linking on both generations. Objective
Sharpie SHALL be used only if P.2 verifies it can inspect the chosen interface.

#### Scenario: a modern or legacy surface is incomplete
- **GIVEN** the baseline of an exact Explore SDK version
- **WHEN** its projection coverage is checked before a stable release
- **THEN** each supported public API is either projected or has a justified documented exclusion
- **AND** an unexplained missing API fails the check

#### Scenario: the iOS strategy is demonstrated rather than assumed
- **GIVEN** the intended modern and frozen-generation iOS SDK/toolchain pairs
- **WHEN** the P.2 spike is executed
- **THEN** it records tested public interface baselines, native linking and lifecycle evidence, or explicit evidenced limitations

### Requirement: The projected surface is enforced by an analyser

Every project shipping a public surface SHALL reference
`Microsoft.CodeAnalysis.PublicApiAnalyzers` and SHALL commit
`PublicAPI.Shipped.txt` and `PublicAPI.Unshipped.txt`.

Any change to a public surface then becomes a compilation error until the file is
updated. The verdict is produced by the compiler, committed, and reviewable in the
pull request; the diff of `PublicAPI.Unshipped.txt` **is** the list of what changed.
No bespoke comparison tool SHALL be written for this.

The two artefacts are not redundant. The upstream baselines say what HERE
changed, before anything is decided. `PublicAPI.*.txt` says what we expose, after
transformation.

#### Scenario: an unannounced surface change cannot merge
- **GIVEN** a branch that removes a public member
- **WHEN** it is compiled
- **THEN** the build fails until `PublicAPI.Unshipped.txt` records the removal

### Requirement: The surface diff decides the version, not the commit label

The published version SHALL be derived from the `PublicAPI.Unshipped.txt` diff: a
removed or reshaped member forces a major from 1.0.0 onwards and a minor before it, as
`release-flow` states, an added member a minor, an empty diff a patch. A release
whose version contradicts its diff SHALL fail its own release check — except 1.0.0
after a 0.x version, which the stability ADR of `release-flow` authorises whatever the
diff.

Conventional Commits remain the authoring convention, but they SHALL NOT be the
authority: a mislabelled commit would otherwise publish a breaking change as a minor
and defeat the only signal downstream repositories receive.

#### Scenario: a mislabelled breaking change is caught
- **GIVEN** a commit prefixed `fix:` whose diff removes a public member
- **WHEN** the release check runs
- **THEN** it fails, naming the removed member and the version the diff requires

### Requirement: Propagation travels with the package, never through the cockpit

Repositories are autonomous. `Meta` SHALL detect, inform and aggregate; it SHALL NOT
open a proposal, own a decision or choreograph work on another repository's behalf.
The protocol between repositories is the published package and its version.

Propagation therefore takes three shapes, selected by the verdict:

- **Empty diff** — the upgrade changed nothing observable. The binding republishes,
  the periodic NuGet reconciliation opens the bump pull requests in the next wave, lock files
  are regenerated, and they merge on green. No repository above has any work.
- **Additive diff** — members were added, none removed or reshaped. The binding
  publishes a minor, and the cascade proceeds as for an empty diff: nothing above
  breaks, and adopting the new surface is each repository's own proposal.
- **Breaking diff** — a member was removed or reshaped. The breaking bump — a major,
  or a minor before 1.0.0 — is the signal. The bump pull request SHALL carry the
  generated surface diff as a diagnostic attachment, so the downstream repository
  receives what changed rather than a red build to decompose. The decision to accept, adapt or defer stays with
  that repository, which tracks the adaptation in its own GitHub issue and updates
  its durable OpenSpec requirements when the contract changes. Deferring a bump
  pauses only its transitive dependents.

#### Scenario: a patch upgrade costs nothing above
- **GIVEN** an SDK upgrade whose `PublicAPI.Unshipped.txt` diff is empty
- **WHEN** the binding publishes
- **THEN** the cascade opens bump pull requests that merge on green
- **AND** no proposal is opened in any repository above

#### Scenario: an additive diff publishes a minor and proposes nothing above
- **GIVEN** an SDK upgrade whose `PublicAPI.Unshipped.txt` diff only adds members
- **WHEN** the binding publishes
- **THEN** the version is a minor and the cascade proceeds as for an empty diff
- **AND** no proposal is opened in any repository above

#### Scenario: a downstream repository decides for itself
- **GIVEN** a binding publishes a breaking bump — a major from 1.0.0 onwards, a minor
  before — after a member was removed or reshaped
- **WHEN** the bump pull request reaches `Here.Sdk.Standard.Adapters`
- **THEN** it carries the surface diff as a diagnostic
- **AND** the adaptation is tracked in `Here.Sdk.Standard.Adapters`, with any durable
  contract change recorded in its OpenSpec requirements

### Requirement: Behaviour changes at constant surface are caught by tests

The analyser sees surface alone. An upgrade that changes a computed route, an
isoline radius or the meaning of an error code passes it untouched.

Such changes SHALL be caught by the integration tests running against real HERE
credentials and by the initial canonical journey checked across the eighteen heads within their supported capabilities. A
proposal raising a pinned version SHALL NOT merge on an empty surface diff alone;
both suites SHALL have run.

#### Scenario: a silent behaviour change is caught
- **GIVEN** an upgrade whose surface diff is empty but which reorders route legs
- **WHEN** the integration suite and the canonical scenario run
- **THEN** the assertion on the expected itinerary fails
- **AND** the proposal must state the behavioural change before it can merge
