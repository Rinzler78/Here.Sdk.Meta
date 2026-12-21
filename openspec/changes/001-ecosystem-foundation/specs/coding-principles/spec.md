# coding-principles

## ADDED Requirements

### Requirement: The standards apply to authored API surfaces

The binding projects SHALL faithfully project the native HERE Explore SDK into
C# interop, including upstream types, primitive arguments, listeners and
callbacks. Generated or mechanically projected signatures SHALL preserve upstream
semantics. The binding adapter glue authored in this ecosystem remains subject
to the applicable dependency, analysis, English, testing and safety rules.

The wrappers `Android`, `iOS` and `Js` own their C# surface and SHALL apply these
principles to authored APIs, including idiomatic asynchrony, lifecycle management,
domain values and appropriate interface boundaries. They SHALL preserve access to
the native objects for consumers who need platform-specific control.
Higher layers SHALL apply the same authored-surface standards. Wrappers SHALL
isolate portable behavioural logic in an internal project that can be unit tested
without a platform workload or device.

#### Scenario: a binding preserves a projected primitive

- **GIVEN** the HERE Android SDK exposing `GeoCoordinates(double, double)`
- **WHEN** the binding projects it
- **THEN** the upstream signature is preserved

#### Scenario: a wrapper owns the adaptation

- **GIVEN** the same native coordinate operation
- **WHEN** an authored wrapper exposes that operation
- **THEN** its API represents coordinate semantics and offers deliberate native access

### Requirement: Clean Architecture, with the dependency rule enforced executably

Source dependencies SHALL point inward only. Contracts and domain types SHALL NOT
reference infrastructure, platform, or user-interface assemblies.

The rule SHALL be enforced by a check that inspects the compiled assemblies and
fails the build on any outward reference — not by review, and not by convention.
A rule that is only written is not a rule. The forbidden references a layer declares
are matched against the assembly names its compiled output references, framework
assemblies included, as well as against its declared packages.

#### Scenario: an inward layer cannot reach outward
- **GIVEN** a contract assembly that gains a reference to an HTTP client
- **WHEN** the architecture check runs
- **THEN** the build fails and names the offending reference

#### Scenario: the check is part of every build
- **GIVEN** any repository in the ecosystem
- **WHEN** `./scripts/build.sh` runs
- **THEN** the architecture check runs as part of it, not as a separate optional step

### Requirement: Collaborators are injected at composition boundaries

Service collaborators SHALL be received through constructors. Interfaces SHALL
be used at architectural boundaries or where substitution is justified;
internal concrete collaborators are permitted. Globally accessible static
singletons, global mutable state and service locators SHALL NOT be used.
A DI-managed singleton lifetime is permitted when appropriate to the service's
lifecycle and documented ownership.

Each package supplying services SHALL expose exactly one registration extension
— `AddHereSdk…(this IServiceCollection, …)` — as its composition entry point.
Packages supplying only types, contracts or bindings need not depend on DI.

#### Scenario: no global static singleton

- **GIVEN** a library introducing a publicly accessible static mutable service instance
- **WHEN** its architecture checks run
- **THEN** the violation fails the build

#### Scenario: a consumer can substitute a provider

- **GIVEN** a consumer that registers `Abstractions.Testing` instead of a provider
- **WHEN** the application runs
- **THEN** every dependency resolves and no HERE credential is required

### Requirement: SOLID is enforced by analysers, not by intention

`Rinzler78.Build` SHALL enable the .NET analysers, the code-style analysers and
`TreatWarningsAsErrors` on every project — **libraries and demonstration
applications alike**. A sample shipped with warnings undermines exactly what the
sample exists to demonstrate. Interfaces SHALL be segregated by capability when they define a justified boundary;
internal concrete types SHALL remain concrete unless substitution is needed.

#### Scenario: a warning cannot be ignored
- **GIVEN** a library project
- **WHEN** any analyser raises a warning
- **THEN** the build fails

### Requirement: Value objects carry their invariants

Domain quantities with semantics, units or invariants — coordinates, distances,
durations, bearings and domain identifiers — SHALL be represented by types that
validate at construction and are immutable thereafter. Authored public APIs SHALL
use those types when accepting or producing such values. Primitive technical
values without domain semantics remain valid. Enforcement SHALL target the domain
semantics of authored API signatures, including nested types; it SHALL NOT ban
all primitive types or all `double` signatures. The native projection exception
remains explicit.

#### Scenario: a technical primitive is allowed

- **GIVEN** an authored technical API using a primitive without domain semantics
- **WHEN** its public surface is checked
- **THEN** the primitive is allowed without a fabricated value object

#### Scenario: an invalid coordinate cannot be constructed
- **GIVEN** a latitude of 91 degrees
- **WHEN** the coordinate type is constructed
- **THEN** it throws, and no invalid instance can exist

### Requirement: Asynchrony is complete and cancellable

Authored APIs for potentially blocking input or output SHALL expose asynchronous
operations and support `CancellationToken` where the underlying operation permits
cancellation. Native synchronous lifecycle and UI operations may remain synchronous.
Where the SDK cannot cancel work already in progress, the API SHALL document its
cancellation semantics. `async void` SHALL NOT be used outside
event handlers. Blocking on asynchronous work — `.Result`, `.Wait()`,
`GetAwaiter().GetResult()` — SHALL NOT appear in library code.

#### Scenario: a long search is cancelled
- **GIVEN** a search in flight
- **WHEN** the caller cancels its token
- **THEN** the operation stops and throws `OperationCanceledException`

### Requirement: Logging is structured and free of secrets

Libraries SHALL log through `Microsoft.Extensions.Logging` with structured message
templates and named placeholders. String interpolation into log messages SHALL NOT
be used. Credentials, tokens and full request URLs containing keys SHALL NOT be
logged at any level.

#### Scenario: a key never reaches the log
- **GIVEN** a request carrying an API key
- **WHEN** the request is logged at debug level
- **THEN** the key is redacted in the emitted message

### Requirement: The whole ecosystem is written in English

Source code, identifiers, comments, XML documentation, commit messages, pull request
descriptions, issues, ADRs and specifications SHALL be written in English (en-US).
`cspell` with `language: en` SHALL run as a blocking pre-commit hook over changed files, including tests, scripts,
configuration and documentation. Full-tree spelling SHALL run in the full
integration grid.

#### Scenario: a French comment is refused
- **GIVEN** a comment written in French
- **WHEN** the developer commits
- **THEN** the spelling hook fails and the commit is refused

### Requirement: Test-driven development and counterfactual verification

Every feature and every bug fix SHALL be developed test-first. Every committed
revision SHALL pass its applicable checks.

CI SHALL verify behavioural changes in feature and bug-fix pull requests by
running the added or modified tests on the proposed implementation and on a
temporary reconstruction of the base with those tests and their required test
fixtures. The tests SHALL pass with the implementation and at least one SHALL
fail for the intended missing or incorrect behaviour without it. A failure
caused solely by compilation, setup or infrastructure SHALL NOT count as proof.
For a new public API, a base-compatible surface probe SHALL establish the missing
member and candidate tests SHALL exercise its behavior.
The result verifies the regression or feature test's sensitivity; it SHALL NOT
claim to prove the historical order in which the implementation was written.

#### Scenario: a feature test detects the missing behaviour
- **GIVEN** a feature pull request with green commits and a test exercising the new behaviour
- **WHEN** CI runs the test against the proposed implementation and the reconstructed base
- **THEN** it passes against the proposal and fails for the expected behaviour against the base

#### Scenario: a fix without an effective regression test is refused
- **GIVEN** a bug-fix pull request
- **WHEN** its changed tests pass both with and without the fix
- **THEN** CI refuses the pull request

### Requirement: No lazy mechanism without a diagnosis and an explicit decision

Suppression comments, ignore lists, disabled hooks, commented-out tests and renames
that dodge a check SHALL NOT be introduced. A blocking check signals a root cause to
fix, never an obstacle to bypass.

Where a suppression is genuinely unavoidable, it SHALL carry a justification naming
the root cause and an ADR or issue tracking its removal. A suppression without a
justification SHALL fail the build. The justification is written on the same line as a
`#pragma warning disable`, and in the `Justification` argument of a `SuppressMessage`;
generated code, marked `<auto-generated`, is exempt.

#### Scenario: an unjustified suppression fails
- **GIVEN** a `#pragma warning disable` with no justification comment
- **WHEN** the build runs
- **THEN** it fails, naming the file and the suppressed rule
