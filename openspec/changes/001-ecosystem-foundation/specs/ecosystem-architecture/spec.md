# ecosystem-architecture

## ADDED Requirements

### Requirement: A native wrapper depends only on its own binding

A package in the wrapper layer (`Here.Sdk.Android`, `Here.Sdk.iOS`, `Here.Sdk.Js`)
SHALL declare exactly one `PackageReference` inside the ecosystem: its own binding
package. It SHALL NOT reference `Common`, `Abstractions`, or any other
ecosystem package.

Its public surface SHALL expose the supported HERE Explore SDK capabilities in
idiomatic C#, including direct access to the projected native types. It SHALL
own object lifecycle, disposal and resource management, translating callbacks
and asynchronous operations into portable C# patterns where the target allows.
Paid Navigate APIs, offline maps and native HERE positioning are outside scope.

#### Scenario: Android wrapper stays standalone
- **GIVEN** `Here.Sdk.Android` is built
- **WHEN** its resolved dependency graph is inspected
- **THEN** the only ecosystem package present is `Here.Sdk.Bindings.Android`
- **AND** a CI check fails the build if any other ecosystem package appears

#### Scenario: a single-platform consumer pays no abstraction cost
- **GIVEN** an application that targets Android only
- **WHEN** it references `Here.Sdk.Android` alone
- **THEN** it compiles and runs without `Here.Sdk.Abstractions` being restored

### Requirement: Standardisation is a layer above, with one entry point

Standardisation SHALL be implemented as adapter packages placed above the wrappers
— `Standard.Android`, `Standard.iOS`, `Standard.Js` — each translating one wrapper
to the common contract and owned by `Here.Sdk.Standard.Adapters`. The façade
SHALL reside in its own repository, `Here.Sdk.Standard`.

A single multi-targeted façade, `Here.Sdk.Standard`, SHALL be the only package an
integrator references to obtain platform abstraction **on the native targets**. Its
dependencies SHALL be conditioned by target framework so that no condition is
required in the consuming project:

| Consumer target framework | Resolved |
|---|---|
| `net10/11.0-android`, `monoandroid13.0` | `Standard.Android` — supported Explore capabilities |
| `net10/11.0-ios`, `xamarinios10` | `Standard.iOS` — supported Explore capabilities |
| `netstandard2.0`, `net10/11.0` | `Rest` — search, routing and related services; deferred `Navigation` only after P.3 |

Two consequences SHALL be documented in the façade's `README.md`, because an
integrator discovers them otherwise at run time:

- **`Standard.Js` is deliberately outside the façade.** Blazor WebAssembly targets
  `net10.0` or `net11.0` exactly like a console, a WPF host or a server application; the target
  framework cannot distinguish them, so no conditional dependency can select it.
  `Here.Sdk.Blazor` references `Standard.Js` explicitly, and an application wanting
  JavaScript rendering references `Here.Sdk.Blazor`.
- **The portable fallback carries no map renderer.** It provides services and, if the deferred P.3 work is accepted, simulated
  guidance. A Windows or server application that needs a map SHALL additionally
  reference `Here.Sdk.Blazor` and host it in a `BlazorWebView`.

#### Scenario: the portable fallback is honest about the map
- **GIVEN** a WPF application referencing only `Rinzler78.Here.Sdk.Standard`
- **WHEN** it resolves the service collection
- **THEN** search, routing and any supported traffic services resolve
- **AND** no map view type is registered, the README naming `Here.Sdk.Blazor` as the
  renderer to add

#### Scenario: one reference, no condition
- **GIVEN** a MAUI application targeting Android, iOS, Windows and Mac Catalyst
- **WHEN** it declares `<PackageReference Include="Rinzler78.Here.Sdk.Standard" />`
  with no `Condition` attribute
- **THEN** restore resolves `Standard.Android` on the Android head, `Standard.iOS`
  on the iOS head, and the portable REST implementation on the others
- **AND** a single `AddHereSdk()` registers the correct provider on each head

### Requirement: Capability asymmetry is carried by the type system

Capabilities that a target cannot honour SHALL be absent from the contracts that
target implements, never present and failing at runtime.

| Contract | Content | Implemented by |
|---|---|---|
| `Abstractions` | search, geocoding, routing, traffic | `Standard.Android`, `Standard.iOS`, `Standard.Js`, and `Rest` for the portable fallback |
| `Abstractions.Rendering` | functional map operations and events | `Standard.Android`, `Standard.iOS`, `Standard.Js` |
| `Abstractions.Navigation` (deferred, P.3) | simulated guidance from route instructions | `Here.Sdk.Navigation` — portable C# engine, subject to technical and entitlement proof |

`Abstractions.Testing` SHALL provide fakes for the initial two contracts and the
deferred navigation contract if it is realised. The portable REST fallback SHALL
carry no rendering implementation. Platform-specific views remain concrete;
the shared rendering contract SHALL describe operations and events (camera, map
objects, route display, selection), never a common platform view type.
The repository SHALL NOT expose paid Navigate, offline or native HERE positioning
contracts. Initial routing includes route instructions; simulated guidance is
conditional on P.3.

#### Scenario: the web cannot call what it cannot do
- **GIVEN** a Blazor application referencing the ecosystem
- **WHEN** the developer looks for offline map APIs in completion
- **THEN** no such type is visible, because the ecosystem exposes no offline contract

### Requirement: Providers compose independently and preserve capability boundaries

Search, routing and rendering implementations SHALL be independently composable.
A provider SHALL own its own state and lifecycle. Contracts SHALL evolve with the
underlying HERE capabilities, including breaking evolution under SemVer. Additional
available capabilities SHALL be exposed through specialized optional interfaces,
registered by supporting providers and resolved via application DI composition.
Expected service failures SHALL be represented by typed outcomes; unexpected
technical failures SHALL use exceptions, with cancellation preserving its contract.

#### Scenario: a route service and a map renderer are composed independently
- **GIVEN** a REST route provider and a supported native renderer
- **WHEN** a route is requested and returned successfully
- **THEN** the renderer displays the route using the common contract

#### Scenario: a provider does not support an optional capability
- **GIVEN** two providers with different capabilities
- **WHEN** the application composes one that lacks a specialized capability
- **THEN** the corresponding interface is not registered

#### Scenario: a route service reports an expected quota failure
- **GIVEN** a provider reporting an exhausted quota
- **WHEN** a route request completes
- **THEN** the service returns a typed quota failure consumable by the presentation engine

### Requirement: Map synchronization is optional and independent of providers

`Standard` SHALL expose a map-specific synchronization component that connects
multiple rendering providers without owning their native resources. When enabled,
it SHALL synchronize mutually supported functional cartographic state and interactions
bidirectionally, including camera, zoom, layers, markers, displayed routes and
selection. Each provider SHALL continue managing its own state. When disabled,
providers SHALL operate independently. On reactivation, the last user-manipulated
provider SHALL supply the state to propagate. Propagation SHALL avoid feedback
loops and SHALL release subscriptions when participants detach or the synchronizer
is disposed. Unsupported provider-specific state remains local. The application
SHALL preserve transferable state when replacing a renderer. Presentation may
observe the map state or send intents through its contract.

#### Scenario: two maps synchronize and then diverge
- **GIVEN** native and JavaScript rendering providers connected to the synchronizer
- **WHEN** synchronization is enabled and either map is manipulated
- **THEN** the other map reflects mutually supported changes without feedback loops
- **AND** disabling synchronization permits independent changes
- **AND** re-enabling it propagates the last user-manipulated map's state

### Requirement: Presentation shares a HERE-specific state and intent engine

The presentation layer SHALL expose a shared engine with immutable journey state,
explicit user intents and deterministic state transitions. Presentation pattern
and platform adapters SHALL consume the engine and map intents, state and effects
to native UI lifecycle and bindings. The engine SHALL remain specialised to the
HERE journey while platform views and map providers remain concrete.

#### Scenario: a journey intent has the same effect in two heads
- **GIVEN** two presentation adapters consuming the same engine and fake services
- **WHEN** the same search or route intent is processed
- **THEN** both receive equivalent immutable state and effects

### Requirement: Simulated C# guidance is conditional on a separate feasibility decision

P.3 SHALL prove whether a portable C# engine can use permitted Explore and REST
route data and simulated position input to deliver useful guidance within HERE's
entitlement. Until technical and entitlement evidence is approved, `Navigation`
and `Abstractions.Navigation` SHALL remain deferred. The initial journey SHALL
handle search, route calculation, route display and instructions without guidance.

#### Scenario: guidance feasibility has not been established
- **GIVEN** P.3 is open or has an unfavourable verdict
- **WHEN** the initial ecosystem is published
- **THEN** the route instructions work and no simulated guidance package is required

### Requirement: Repositories reference each other only through published packages

An ecosystem repository SHALL NOT contain a `ProjectReference` to a project owned
by another repository. Cross-repository dependencies SHALL be expressed as
`PackageReference` to nuget.org.

During extraction of a contract from existing implementations, prerelease versions
(`1.0.0-alpha.N`) SHALL be used to close the loop. Nothing SHALL be published in
stable form before extraction is complete. Each extraction repository SHALL be
made public before its first conforming alpha package is published, so consumers
can read its source and SourceLink. The toolchain repositories, `Rinzler78.Toolkit`
and `Here.Sdk.Build`, take no part in extraction and SHALL be public from creation.
The repository SHALL satisfy the publication gates defined in `release-flow`
before it ships an alpha.

#### Scenario: no project reference crosses a repository boundary
- **GIVEN** any repository in the ecosystem
- **WHEN** its project files are scanned for `ProjectReference`
- **THEN** every target resolves inside the same repository

### Requirement: The eight layers are enumerated, and every ecosystem library belongs to one

The architecture SHALL be described as eight layers, and every published ecosystem library
SHALL map to exactly one of them. Every repository that publishes an ecosystem
library SHALL occupy exactly one layer. The map governs what an application and a package
may reference: nothing may depend on a layer above its own. It does not group
demonstrations, which are counted per package in `demonstration`.

| # | Layer | Packages |
|---|---|---|
| 1 | Binding | `Bindings.Android`, `Bindings.iOS`, `Bindings.Js` |
| 2 | Wrapper | `Android`, `iOS`, `Js` |
| 3 | Contracts and shared primitives | `Common`, `Abstractions`, `.Rendering`, `.Testing`, `.Navigation` (deferred) |
| 4 | Portable services | `Rest`, `Navigation` (deferred) |
| 5 | Presentation | `Presentation`, `.Mvp`, `.Mvvm`, `.Android`, `.iOS` |
| 6 | Standardisation adapters | `Standard.Android`, `Standard.iOS`, `Standard.Js` |
| 7 | Façade | `Standard` |
| 8 | Cross-platform heads | `Blazor`, `Forms`, `Maui` |

`Rinzler78.Build`, `Rinzler78.Templates` and `Here.Sdk.Build` belong to no layer:
they are toolchain artefacts rather than ecosystem packages. Their demonstration
exemption is declared in `demonstration`, which remains the single authority on what
needs a sample.

The vocabulary of this table is itself data, not code. `Rinzler78.Build` supplies
the mechanism that validates a layer and refuses an outward dependency;
`Here.Sdk.Build` declares **which** layers exist and what each may not depend on;
each repository declares, in its own generated `.props`, the single layer it sits
in. Three levels, because the three things have three lifetimes: a mechanism that
outlives the domain, a vocabulary shared across the ecosystem, and a position
that belongs to one.

#### Scenario: a new package cannot exist outside the map
- **GIVEN** a proposal adding a package
- **WHEN** the ecosystem audit runs
- **THEN** it fails unless the package is assigned to one of the eight layers

### Requirement: The cockpit obtains sources through submodules, and follows the tips

Every repository of the ecosystem SHALL appear in `Meta` as a git submodule under
`repos/<repository name>`, tracking `develop`.

The second cockpit obligation — building the whole graph from sources, each
repository against the others' `develop` — presupposes that `Meta` has those
sources. Nothing said how it obtained them, and a nightly job that cannot check out
the graph cannot build it.

The commit a submodule pins SHALL be treated as a bootstrap default, not as a
dependency. The nightly integration build SHALL run `git submodule update --remote`
first, so that it builds the **tips** of `develop` and not the commits `Meta`
happens to have recorded. A pinned commit that is never refreshed would turn the
one job designed to catch drift into a job that reproduces it.

This SHALL NOT weaken the rule that repositories reference each other only through
published packages. A submodule gives `Meta` a working copy; it creates no
`ProjectReference`, and no repository gains a source dependency on another. The
from-sources nightly is the deliberate exception, and it exists precisely to see
what the package boundary hides — an API break that no repository's own continuous
integration can observe.

#### Scenario: the nightly builds the tips, not the pins
- **GIVEN** a submodule pinned to a commit three days old
- **WHEN** the nightly integration job runs
- **THEN** it refreshes every submodule to the tip of `develop` before building
- **AND** the recorded pins are irrelevant to the result

#### Scenario: a submodule does not become a build dependency
- **GIVEN** a repository whose sources are present under `repos/`
- **WHEN** any project file in the ecosystem is inspected
- **THEN** it references its dependencies as `PackageReference`, never as a
  `ProjectReference` reaching into a sibling submodule

### Requirement: Meta is a cockpit with five obligations, and it is public

`Meta` SHALL be public and SHALL publish no package. Beyond the ecosystem-level
durable OpenSpec requirements and the realisation order tracked in GitHub Issues
and Projects, it SHALL carry five
obligations, and a cockpit missing any of them is documentation rather than
orchestration:

1. **The release cascade** — topological, wave by wave, reconciling published
   NuGet versions periodically, as specified in `release-flow`. A blocked repository
   delays only its transitive dependents.
2. **Nightly integration CI** — building the whole graph **from sources**, each
   repository against the others' `develop`, which is the only mechanism that
   catches an API break before it reaches nuget.org. No repository's own CI can see it.
3. **The aggregated board and the demonstration gallery**, published to GitHub Pages.
4. **The ecosystem audit** — one nightly job, non-blocking, reporting into issues.
   Four names circulated for it during design; there is exactly one, and it checks:
   - **catalogue containment** — every published package within the catalogue scope
     defined in `package-topology` appears in its topology table;
   - **demonstration coverage** — every package has its sample, exemptions aside;
   - **task-state truth** — GitHub Issues and Projects reflect merged pull requests
     and delivery evidence, with no undelivered work marked complete;
   - **ADR integrity** — no committed artefact contradicting an accepted ADR without
     a superseding one, and no deny rule naming a branch the flow never creates;
   - **harness drift** — which repositories lag the published template version.
5. **Ecosystem-level ADRs**, including one that **argues the poly-repository choice**
   — disjoint lifecycles, incompatible runner matrices, independent per-package
   publication. Without that ADR the cockpit reads as a cure for a self-inflicted
   disease.

`Meta` SHALL NOT hold templates, and SHALL NOT push commits into sibling
repositories other than the bump pull requests of the cascade.

#### Scenario: an API break is caught before publication
- **GIVEN** a breaking change merged to `develop` in `Common`
- **WHEN** the nightly integration job builds `Abstractions` against that `develop`
- **THEN** the job fails and opens an issue in `Meta`, before any release exists

#### Scenario: the cockpit is readable by a prospect
- **GIVEN** the public `Meta` repository
- **WHEN** a visitor opens it
- **THEN** the dependency graph, the realisation order, the gallery and the ADRs
  are readable without any account
