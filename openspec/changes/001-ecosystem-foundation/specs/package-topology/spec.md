# package-topology

## ADDED Requirements

### Requirement: Package identifiers are prefixed, namespaces are not

Every ecosystem library package identifier SHALL be prefixed `Rinzler78.Here.Sdk.`.
The two domain-agnostic Toolkit packages SHALL retain `Rinzler78.Build` and
`Rinzler78.Templates`. C# namespaces SHALL remain `Here.Sdk.*`. Only `<PackageId>` carries the prefix.

#### Scenario: identifier and namespace differ
- **GIVEN** the package `Rinzler78.Here.Sdk.Common`
- **WHEN** a consumer adds `using Here.Sdk;`
- **THEN** the types resolve

### Requirement: The ecosystem targets nineteen repositories and twenty-eight packages

The initial ecosystem SHALL consist of eighteen repositories publishing twenty-six
packages. The target including deferred Navigation is nineteen repositories,
eighteen publishing twenty-eight packages, as enumerated below. Any addition or removal
SHALL require an update to the durable OpenSpec requirements.

| Repository | Packages |
|---|---|
| `Rinzler78.Toolkit` | `Rinzler78.Templates`, `Rinzler78.Build` — **domain-agnostic**; this ecosystem is its first consumer, not its subject |
| `Here.Sdk.Build` | `Build` — the domain specialisation: the layer vocabulary and the non-affiliation fragment |
| `Here.Sdk.Meta` | none — orchestration cockpit, public |
| `Here.Sdk.Common` | `Common` |
| `Here.Sdk.Abstractions` | `Abstractions`, `.Rendering`, `.Testing`, `.Navigation` (deferred P.3) |
| `Here.Sdk.Rest` | `Rest` |
| `Here.Sdk.Navigation` (deferred P.3) | `Navigation` |
| `Here.Sdk.Presentation` | `Presentation`, `.Mvp`, `.Mvvm`, `.Android`, `.iOS` |
| `Here.Sdk.Bindings.Android` | `Bindings.Android` |
| `Here.Sdk.Bindings.iOS` | `Bindings.iOS` |
| `Here.Sdk.Bindings.Js` | `Bindings.Js` |
| `Here.Sdk.Android` | `Android` |
| `Here.Sdk.iOS` | `iOS` |
| `Here.Sdk.Js` | `Js` |
| `Here.Sdk.Standard.Adapters` | `Standard.Android`, `Standard.iOS`, `Standard.Js` |
| `Here.Sdk.Standard` | `Standard` |
| `Here.Sdk.Blazor` | `Blazor` |
| `Here.Sdk.Forms` | `Forms` |
| `Here.Sdk.Maui` | `Maui` |

During realisation the ecosystem is incomplete by construction, so the audit checks
containment within the ecosystem catalogue: every published package under
`Rinzler78.Here.Sdk.*`, plus the exact identifiers `Rinzler78.Build` and
`Rinzler78.Templates`, SHALL appear in the table. An unlisted package within that
scope SHALL fail the audit. Other packages are outside the catalogue. Equality
SHALL be asserted against the active scope once its realisation order is complete.
The deferred packages SHALL remain unpublished until P.3 demonstrates feasibility
and entitlement.

#### Scenario: an unplanned package is caught immediately
- **GIVEN** a package published under the `Rinzler78.Here.Sdk.` prefix that the table does not list
- **WHEN** the ecosystem audit runs
- **THEN** it reports the package as unplanned

#### Scenario: an incomplete ecosystem does not fail the audit
- **GIVEN** realisation is part-way and some packages are published
- **WHEN** the ecosystem audit runs
- **THEN** it reports N of twenty-six initially or N of twenty-eight if P.3 is accepted, N being the number published, without raising a failure

### Requirement: The target framework matrix is complete on both layers

Portable packages SHALL target `netstandard2.0`, `net10.0` and `net11.0`.

Platform packages SHALL target `monoandroid13.0`, `xamarinios10`,
`net10.0-android`, `net11.0-android`, `net10.0-ios` and `net11.0-ios`. Modern
applications SHALL target .NET 11 after the compatibility canary proves the SDK,
workloads, native linking and host platforms. Windows and Mac Catalyst heads
SHALL use their matching .NET 11 target frameworks if that canary succeeds.

The JavaScript column is exempt from `netstandard2.0`. `Bindings.Js`, `Js` and
`Standard.Js` SHALL target `net10.0` and `net11.0`, each conditioning the matching
`Microsoft.JSInterop` version. No Xamarin generation exists in this column.

#### Scenario: a .NET Framework consumer resolves the portable layer
- **GIVEN** a project targeting `net472`
- **WHEN** it references `Rinzler78.Here.Sdk.Rest`
- **THEN** the `netstandard2.0` asset is selected and restore succeeds

### Requirement: Targets are iOS, Android, Blazor, Windows and macOS

Native rendering SHALL be used on Android and iOS. Windows, macOS (Mac Catalyst)
and the browser SHALL render through the HERE Maps API for JavaScript hosted in a
`BlazorWebView`, requiring no additional package.

Linux SHALL be a supported deployment target for the server and web half only;
Linux desktop is out of scope, with no official `BlazorWebView` and no MAUI support.

#### Scenario: a desktop host renders through the JavaScript engine
- **GIVEN** a WPF application referencing `Rinzler78.Here.Sdk.Blazor`
- **WHEN** it hosts the map component in a `BlazorWebView`
- **THEN** the HERE JavaScript map renders, with no additional package and no
  Windows-specific binding

#### Scenario: Linux desktop is refused explicitly
- **GIVEN** a request to add a Linux desktop head
- **WHEN** the target matrix is consulted
- **THEN** it is refused, and the ADR states that neither MAUI nor `BlazorWebView`
  supports Linux desktop

### Requirement: Every HERE package states it is not affiliated with HERE

This is a community project. Every package whose identifier begins
`Rinzler78.Here.Sdk.` SHALL carry, in its `<Description>` and in its `README.md`, a statement that it is not affiliated with, endorsed by, or
supported by HERE Technologies, and that consumers must obtain their own HERE
credentials and comply with HERE's Developer Agreement independently.

The statement SHALL be enforced by `Here.Sdk.Build`, which declares it as the
required description fragment of the generic mechanism in `Rinzler78.Build`. It
SHALL NOT live in the agnostic package: a toolkit published under a personal prefix
cannot impose a third party's commercial notice on consumers who have nothing to do
with that third party.

Publishing twenty-six packages named `Here.Sdk.*` without that statement is a
trademark and expectation risk, not a formality.

#### Scenario: the disclaimer travels with the package
- **GIVEN** any published `Rinzler78.Here.Sdk.*` package
- **WHEN** its `.nuspec` description is read on nuget.org
- **THEN** the non-affiliation statement is present
- **AND** a packaging check fails the build if it is missing

