# demonstration

## ADDED Requirements

### Requirement: One visual application per level, exercising only its own layer

Modern application targets use .NET 11 where P.4 succeeds, otherwise .NET 10
on that platform until a successful canary. The table shows the preferred targets.

Every published package SHALL be demonstrated by a visual application under
`samples/` in the owning repository. An application SHALL NOT reference any package
situated above the layer it demonstrates, except the façade sample host MAY
reference the Blazor and MAUI UI hosting packages for its renderer comparison.
The production façade package remains independent of UI packages.

Coverage is per package, and the exemptions below are the only ones. The eight-layer
map of `ecosystem-architecture` governs what an application may **reference**; it
does not group applications. `Rest` and `Navigation` share layer 4 and are
demonstrated separately, because what each proves is different.

| Exempt package | Why |
|---|---|
| `Rinzler78.Build` | A props/targets package; its demonstration is that the repositories import it and behave identically in IDE and CI. |
| `Abstractions`, `.Rendering`, `.Navigation` (deferred) | Contracts with no implementation; demonstrated through `Abstractions.Testing`, which fakes the realised contracts. |
| `Presentation.Mvp`, `.Mvvm`, `.Android`, `.iOS` | Pattern adapters; demonstrated through the native and cross-platform samples that consume them. |
| `Rinzler78.Templates` | A `dotnet new` template pack; its demonstration is that the harness regenerates from it byte-identically. |
| `Here.Sdk.Build` | A props/targets package declaring the domain's layer vocabulary and its non-affiliation fragment; its demonstration is that a project violating either cannot build. |

Any package outside the exemption table without a demonstration SHALL be reported by
the **ecosystem audit** defined in `ecosystem-architecture`. The eight-layer map
governs what an application may reference, not how many applications exist.

The sample matrix is therefore an executable proof of the dependency graph, which
no demonstration concentrated at the top of the stack can provide.

#### Scenario: a sample cannot reach upward
- **GIVEN** the sample application of `Here.Sdk.Bindings.Android`
- **WHEN** its dependency graph is inspected
- **THEN** `Here.Sdk.Android` is absent

### Requirement: All applications demonstrate the canonical journey within their capabilities

The initial canonical journey SHALL be search a place, calculate a route,
display the route and read its instructions. Simulated guidance SHALL be added
only after the P.3 technical and entitlement spike establishes its feasibility. Every demonstration SHALL implement the steps its layer and package
can support, without importing a higher layer or simulating an unsupported step
as a real capability. Only demonstrations capable of the entire journey SHALL implement all its
initial steps. Each `README.md` SHALL describe the demonstrated steps
and state in one sentence what this level adds relative to the level below.

The initial matrix SHALL have twenty-nine applications including its platform
heads. The deferred Navigation sample adds one application if P.3 is accepted,
bringing the target to thirty.

#### Scenario: the gallery reads as a staircase
- **GIVEN** the gallery page published by `Meta`
- **WHEN** a visitor opens it
- **THEN** the applications are ordered by layer, each with its one-sentence delta

### Requirement: Applications multiply by project system, never by .NET vintage

Where both generations exist, one application SHALL be produced per project system
— one Xamarin, one .NET 11 after its compatibility canary. The .NET 10 library
target SHALL be proven by CI compatibility projects referencing the produced
package and failing on regression, without additional applications.

#### Scenario: net10.0 is proven without an application
- **GIVEN** a compatibility project targeting `net10.0`
- **WHEN** the package under test introduces an API regression
- **THEN** the build fails and the pull request is blocked

### Requirement: Each application declares its target architecture

| Package | Framework | Architecture |
|---|---|---|
| `Bindings.iOS` | .NET 11 iOS | none, deliberately — one screen |
| `Bindings.Android` | .NET 11 Android | none, deliberately — one screen |
| `Bindings.Js` | Blazor WASM | none, deliberately — one component |
| `iOS` | Xamarin.iOS | MVC Cocoa |
| `iOS` | .NET 11 iOS | MVVM-C |
| `Android` | Xamarin.Android | MVP |
| `Android` | .NET 11 Android | MVVM, unidirectional data flow |
| `Js` | Blazor WASM | components and injected services |
| `Standard.iOS` | .NET 11 iOS | MVVM-C |
| `Standard.Android` | **Xamarin.Android** | **MVVM, unidirectional data flow** |
| `Standard.Js` | Blazor WASM | components and injected services |
| `Standard` façade | MAUI, four heads | MVVM, plus provider selector |
| `Blazor` | WASM, Server, WPF host, WinForms host | components and injected services |
| `Forms` | Xamarin.Forms — Android and iOS | MVVM |
| `Maui` | MAUI — four heads | MVVM |
| `Abstractions.Testing` | Blazor WASM | components and injected services |
| `Common` | Blazor WASM | components and injected services |
| `Rest` | Blazor Server | components and injected services |
| `Navigation` (deferred P.3) | Blazor Server | components and injected services |
| `Presentation` | Blazor WASM | components and injected services |

Each choice SHALL be justified by an ADR in the owning repository. The binding
demonstrations SHALL carry no architecture: introducing a pattern would obscure
what they prove.

#### Scenario: the Android ADR explains the apparent regression
- **GIVEN** a reviewer who knows Google recommends MVVM with unidirectional data flow
- **WHEN** they find MVP in the Xamarin.Android sample
- **THEN** `ADR-0001` states that Google's guidance presupposes Compose or XML
  DataBinding, that .NET Android has neither, and that without a binding engine
  MVVM degenerates into MVP under another name

### Requirement: The standardisation level shares one logic file across generations

The `Standard.iOS` and `Standard.Android` demonstrations in
`Here.Sdk.Standard.Adapters` SHALL share the same
business-logic source file, compiled unchanged into a **.NET 11 iOS** application
and into a **Xamarin.Android** application.

One file, two platforms, two framework generations, two native user interfaces —
and the Android side additionally proves in-place modernisation of a Xamarin estate
without rewriting it.

The file SHALL be **linked**, not copied: both project files reference the same path
under a shared folder, so there is one source of truth and no possibility of drift.

#### Scenario: both projects link the same path
- **GIVEN** the two standardisation samples
- **WHEN** CI resolves the `Compile` items of both projects
- **THEN** both include the identical absolute path to the shared logic file
- **AND** the presence of a copy of that file anywhere under `samples/` fails the build

### Requirement: The façade demonstration swaps providers at runtime

The façade application SHALL expose native and JavaScript rendering on Android
and iOS, the latter hosted in a `BlazorWebView`. It SHALL allow switching renderers
while preserving transferable state and demonstrate both renderers simultaneously,
with an enable/disable control for bidirectional synchronization. Search and route
services SHALL be independently composed; presentation and business-logic code
remain shared. The last user-manipulated map supplies the reference state when
synchronization is re-enabled.

Its `README.md` SHALL state explicitly that JavaScript rendering on mobile is a
demonstration of interchangeability and describe WebView performance and the
Explore capability limits of both providers.

#### Scenario: the map engine changes, the code does not
- **GIVEN** the façade application running on Android
- **WHEN** the user switches the provider selector
- **THEN** the map re-renders through the JavaScript engine
- **AND** transferable map state is preserved
- **AND** no business-logic assembly is reloaded or recompiled

#### Scenario: the simultaneous maps can be synchronized independently
- **GIVEN** both map renderers displayed on a supported mobile head
- **WHEN** a visitor toggles synchronization off, manipulates either map, and enables it again
- **THEN** the maps synchronize from the last manipulated map
- **AND** their search and routing services continue to operate independently of rendering

### Requirement: Demonstrations are published as release artifacts and web applications

Every demonstration SHALL produce a release artifact. The WebAssembly
demonstrations SHALL also be published as static sites on GitHub Pages. The two
initial Blazor Server demonstrations, `Rest` and `Blazor` Server, SHALL run on one
shared public server; deferred `Navigation` joins only if P.3 is accepted. Public
applications SHALL never use the owner’s HERE credentials. Upper-layer samples
SHALL offer fake data by default; visitors supply their own credentials when
using real HERE services, following `secrets`. The gallery SHALL link to the publicly deployed web
application and to the appropriate release artifacts.

#### Scenario: a visitor can reach the web demonstrations
- **GIVEN** the published gallery in `Meta`
- **WHEN** a visitor selects a WASM or Server demonstration
- **THEN** the former opens its site on GitHub Pages and the latter opens its application on the shared server
- **AND** the release artifact remains available
