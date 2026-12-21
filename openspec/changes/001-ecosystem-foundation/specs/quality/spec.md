# quality

## ADDED Requirements

### Requirement: These gates apply to repositories that carry code

Coverage floors, mutation scores, trimming contracts, API documentation,
API-coverage tests and the committed public API baseline of `sdk-updates` all
presuppose a compiled assembly with a public surface. Three repositories have none,
and SHALL be exempt from those six gates rather than made to fail requirements they
cannot satisfy:

| Repository | Why |
|---|---|
| `Here.Sdk.Meta` | Publishes no package. Its only code is the NUKE orchestrator, verified by the cascade actually propagating, and by its own unit tests where it has logic. |
| `Here.Sdk.Build` | Ships a props/targets package declaring the domain's layer vocabulary and non-affiliation fragment. Its verification is that a project violating either cannot build, exercised by a scratch consumer. |
| `Rinzler78.Toolkit` | Ships a props/targets package and a `dotnet new` template pack, neither of which produces an assembly with a public API. Its verification is that it regenerates its own harness byte-identically, and that the repositories import it and behave identically in IDE and CI. |

Every other gate — analysers, warnings as errors, English, pre-commit, Git Flow,
specification validation — SHALL apply to **all** repositories, these three
included. Exemption is from the gates that require an assembly, and from nothing
else.

#### Scenario: the cockpit is not failed for having no library
- **GIVEN** the `Meta` repository, which publishes no package
- **WHEN** CI runs
- **THEN** no coverage, mutation, trimming or DocFX gate is evaluated
- **AND** analysers, spelling, pre-commit and specification validation still are

#### Scenario: the toolkit is verified by regeneration
- **GIVEN** the `Rinzler78.Toolkit` repository
- **WHEN** CI runs
- **THEN** its harness is regenerated from its own template and compared
- **AND** a divergence fails the build

### Requirement: Each project declares its own trimming and AOT contract

Partial trimming is the default on Blazor WebAssembly and on iOS, and trims only
assemblies that opted in. `IsTrimmable` is therefore not a badge: it is the switch
that makes a library shrink in every integrator's Release build.

`Rinzler78.Build` SHALL provide the vocabulary as `<RinzlerTrimContract>` with values
`Committed`, `Analyzed` and `OutOfScope`. Each project SHALL choose its value,
justified by an ADR in its own repository.

- `Committed` — the project marked `IsTrimmable`, and `IsAotCompatible` on the target
  frameworks that support it (`net7.0` and later: on `net6.0` that marking switches the
  trim checks off), a dedicated trimming test application per library.
- `Analyzed` — analyser enabled, no `IsTrimmable` marking,
  `[RequiresUnreferencedCode]` propagated to the public API.
- `OutOfScope` — the project is not a trimming subject at all.

The value is declared **once per project** and applies only to the target frameworks
where trimming exists — `net6.0` and later. The `netstandard2.0` and Xamarin slices
of a multi-targeted project are out of scope by construction, whatever the declared
value; a project SHALL NOT be forced to declare `OutOfScope` because one of its
frameworks predates trimming. `Rinzler78.Build` SHALL apply the contract through
`$([MSBuild]::IsTargetFrameworkCompatible('$(TargetFramework)', 'net6.0'))`.

Native bindings SHALL NOT be marked trimmable unless the upstream projection and
the actual supported target prove it safe; unsupported optimization settings
SHALL NOT be forced. Applications and libraries SHALL use only stable,
supported optimization features verified by the target's canary and gates.

#### Scenario: an integrator is warned rather than crashed
- **GIVEN** an application enabling `PublishTrimmed`
- **WHEN** it calls a binding API annotated `[RequiresUnreferencedCode]`
- **THEN** the build emits a warning naming the API, instead of failing at runtime

### Requirement: The trimming benefit is measured, not declared

Every `Committed` library SHALL record, in its `README.md`, the size in bytes of the
library and of the managed payload of its trimming test application, published trimmed
in `TrimMode` partial (the mode Blazor WebAssembly and iOS apply; the trimmer's own
default, `full`, trims every assembly and shows marking no benefit) with and without
the library marked. The sizes are recorded by a local `--write`: CI holds a token that
cannot commit. The promotion pull request into `master` SHALL re-measure, compile the
application ahead of time, post the sizes on the pull request, and fail when the marked
library exceeds the record by more than 5 %, when marking trims nothing, when the
record is absent or unreadable, when a `Committed` library has no trimming test
application or its application does not publish, or when the application cannot be
compiled ahead of time. The payload is recorded as information and does not
gate: five percent of a framework is a hundred times a library. A WASM payload or an
IPA size belongs to the head that builds one.

#### Scenario: the README carries a number
- **GIVEN** a `Committed` library and its trimming test application
- **WHEN** `scripts/trimming.sh --write` runs
- **THEN** the measured sizes are written to the README block, and nothing around it changes

#### Scenario: a size regression fails the promotion
- **GIVEN** a promotion pull request into `master` whose marked library is more than 5 % over the README's record
- **WHEN** the trimming workflow runs
- **THEN** it fails, and the measured sizes are posted on the pull request beside the recorded ones


### Requirement: Coverage gates the diff, not the file

`Rinzler78.Build` SHALL provide `<RinzlerCoverageContract>` with three values, mirroring
the trimming contract, and each project SHALL declare one:

| Value | Floor | Applies to |
|---|---|---|
| `Enforced` | 90 % lines, 90 % branches | portable libraries, portable adapter and presentation behavior |
| `Reduced` | a floor declared in the project, justified by an ADR | wrappers and platform glue, whose surface is largely delegation |
| `Exempt` | none | binding projections, whose code is generated or reflective and cannot be meaningfully covered |

A `Reduced` floor SHALL be enforced exactly as an `Enforced` one, at the value the
project declares: the contract lowers the bar, it never removes the gate.

An `Exempt` project SHALL still be built, analysed, documented and reviewed;
exemption removes the coverage floor and the diff-coverage gate, and nothing else.
Mutation testing does not apply to it either — a projection produces surviving
mutants with no meaning — so its guarantee comes from the binding's API-coverage
test, which reflects over the bound assembly and fails when a public upstream type
is not projected or covered by a justified exclusion. A project declaring
`Reduced` or `Exempt` without an ADR SHALL fail the build, naming through a project
property the ADR file that argues it. Test projects, trimming applications and demonstration hosts are exempt by
construction. Internal portable libraries containing shipped wrapper or component
behaviour SHALL remain subject to the applicable coverage and mutation gates,
including when they are packaged through another project. A `Reduced` floor
SHALL NOT be lowered without a new ADR superseding the previous one.

Without this mechanism a uniform 90 % floor is unreachable on the binding
projections, and an unreachable gate is a gate nobody enforces.

There SHALL be **no per-file threshold**: it forces tests on code with no behaviour — records,
data transfer objects, binding projections — which detect nothing and discredit the
rest of the suite.

Diff coverage SHALL be enforced at 95 % or above on `Enforced` and `Reduced`
projects: new untested code is refused without punishing trivial existing code. It
SHALL NOT apply to `Exempt` projects, where a large generated diff could never reach
it. Coverage SHALL measure executable behaviour using deterministic exclusions for
generated code and members that consist solely of behaviourless declarations or
compiler-generated auto-properties. Members that validate, transform, branch or
invoke collaborators SHALL remain included. The same exclusions SHALL be applied
to the project and diff calculations, with a scenario proving that changed
behaviour cannot disappear from the denominator. A diff with no coverable lines
or branches SHALL be reported as not applicable.

#### Scenario: a trivial record does not demand a test
- **GIVEN** a value object with only auto-properties
- **WHEN** coverage is computed
- **THEN** no gate requires a test that would assert nothing

### Requirement: Mutation score is the quality signal

Stryker SHALL run on the diff for feature pull requests and in full after merges
into `develop` and during promotions on the portable libraries, with the score published as a badge.

The diff SHALL break below **70 %** of evaluated mutants; the target is 85 %
for both diff and full project scores. Full scores SHALL be compared with previous full
scores of the same project and reported with their mutant counts. A diff with no
evaluated mutants SHALL be reported as not applicable.

It SHALL NOT run on the binding packages, whose projections would produce surviving
mutants with no meaning.

Each full integration run on `develop` SHALL record each project's score and the badge on an orphan
`badges` branch of the repository, written without a pull request since no
integration branch ever merges it. The recorded full score is the baseline for
comparison with subsequent full runs.

#### Scenario: the changed behaviour is measured independently
- **GIVEN** a project whose last full-run score is 90 %
- **WHEN** a pull request changes it and its diff scores 69 %
- **THEN** the pull request fails the fixed 70 % threshold
- **AND** a later full run reports the project score against the last full run

#### Scenario: a test that traverses without verifying is caught
- **GIVEN** a changed method whose only evaluated mutant survives a test without meaningful assertions
- **WHEN** Stryker mutates that method
- **THEN** the diff score is zero and the pull request fails the threshold

### Requirement: Bindings are guaranteed by an API-coverage test

Coverage and mutation do not apply to a mechanically generated projection, so
the binding's guarantee SHALL come from exhaustive API-coverage verification
against the licensed HERE Explore artifact or its authoritative public interop
metadata. The native artifact SHALL be acquired separately through the approved
process; distribution in NuGet is conditional on the licensing and feasibility
pilots P.1 and P.2.

The verification SHALL enumerate all exposed upstream types and members within
the licensed Explore surface, and compare them to the C# projection. It SHALL
carry an explicit, justified exclusion list for upstream members that cannot or
should not be projected; omissions without justification SHALL fail the check.
The binding SHALL achieve this verification before stable publication.
An upstream SDK update SHALL run the same comparison against the newly acquired
artifact. The authored wrapper's internal portable logic SHALL instead be
covered by ordinary unit tests under its coverage contract.

#### Scenario: an unprojected upstream type fails the build

- **GIVEN** an Explore artifact exposing a public class absent from the projection
- **WHEN** the API-coverage check runs
- **THEN** it fails, naming the type, unless the exclusion list justifies it

#### Scenario: an upstream upgrade surfaces its own gaps

- **GIVEN** a proposal raising the pinned native SDK version
- **WHEN** CI runs API-coverage verification against the new artifact
- **THEN** every unprojected public type or member is reported

### Requirement: Every repository carries a README, and a check keeps it true

Every repository SHALL carry a `README.md`, written in the **initial commit** rather
than added later, and SHALL keep it true as the repository changes.

A README is the first thing a visitor sees and frequently the only thing. On an
ecosystem whose purpose is to demonstrate craft, an empty landing page cancels the
benefit of the code beneath it.

Existence SHALL NOT be the check, because a document that describes a command which
no longer exists is worse than an absent one: a reader acts on it. A blocking check
SHALL assert, at minimum:

- the required sections are present — what the repository is, how to run it, and
  under what licence;
- every script verb present in `scripts/` is named in the README;
- every script the README names exists.

The last two directions are both needed: they catch the two ways a README rots — a
capability added without being documented, and a capability removed while its
documentation survives.

For a repository that publishes a package, the `README.md` shipped inside the
`.nupkg` SHALL be the repository's own, so that the page on nuget.org cannot drift
from the page on GitHub.

#### Scenario: an undocumented verb fails the build
- **GIVEN** a new script added under `scripts/`
- **WHEN** the README check runs without the README mentioning it
- **THEN** the build fails, naming the verb

#### Scenario: a removed script leaves no lie behind
- **GIVEN** a README naming `scripts/deploy.sh`, which has been deleted
- **WHEN** the README check runs
- **THEN** the build fails, naming the script that does not exist

### Requirement: The public API is documented and the documentation is built

Every authored public type and member SHALL carry XML documentation. Projection
documentation SHALL preserve upstream meaning and coverage where available. `CS1591` SHALL be an
error on all library projects, so an undocumented public member cannot merge.

Every repository publishing a package **with an API surface** SHALL build a DocFX
site from its XML documentation and publish it to GitHub Pages on release. `Meta` publishes no package, and `Rinzler78.Toolkit` ships a
props/targets package and a template pack, neither of which has an API surface to
document; `Here.Sdk.Build` also has no API surface. All three SHALL carry a written
`README.md` instead. `Meta` SHALL link the published sites from its gallery.

#### Scenario: an undocumented public member blocks the merge
- **GIVEN** a new public method with no XML documentation comment
- **WHEN** the library project builds
- **THEN** `CS1591` is raised as an error and the pull request is blocked
