# Architecture

## Stack

- .NET with C#, targeting .NET 10/11 libraries, .NET 11 modern applications after compatibility validation and the final usable Xamarin generations, because clients run both in production.
- Specification: bounded OpenSpec changes, validated strictly, with GitHub Issues and Projects for planning.
- Generic engineering toolkit consumed as a submodule: `repos/Rinzler78.Toolkit`.

## Decisions

- Poly-repository: initially 18 repositories and 26 packages; 19 and 28 with conditional simulated guidance, with adapters and façade in separate repositories, argued by an ecosystem-level decision record so the cockpit is not a cure for a self-inflicted disease.
- Natives first: the minimum conforming toolkit precedes the first binding; the abstraction is extracted from implementations.
- Explore only. Initial search, routing, display and maneuver instructions; simulated C# guidance is deferred until its spike succeeds. Paid Navigate and offline features are excluded.
- Both Xamarin heads ship as signed release artifacts: neither can reach a public store.
- Toolkit stays domain-agnostic. Domain policy lives in a separate package.

## Constraints

- Build order and publication order differ: construction goes natives first, publication is topological.
- Unit tests never run on a device, so platform assemblies hold glue only.
- Meta publishes no package, so assembly-based gates do not apply to it.

## Placement

- Specification changes go under `openspec/changes/`; accepted ecosystem ADRs live in `docs/architecture/decision-records/`.
- Procedures done outside any tree go under `docs/runbooks/`, written the first time they are done.
- Every other repository of the ecosystem is a submodule under `repos/`.

## Dependencies

- A native wrapper references only its own binding; the binding is faithful interop, while the wrapper owns native lifecycle and C# API design.
- The façade references adapters or the portable fallback. `Common` and contracts share layer 3. `Abstractions.Rendering` represents functional map operations and events; controls remain platform-specific. REST-specific infrastructure belongs in `Rest`. Providers own their own state and lifecycle; service and renderer selection is independent. `Standard` provides optional bidirectional map synchronization, reactivated from the last user-manipulated map. Specialized capabilities are resolved through DI; expected service failures use typed outcomes. Shared conformance suites verify contract implementations.
- The cockpit references repositories only through submodules tracking `develop`.

## Gotchas

- A submodule pin is a bootstrap default, not a dependency. The nightly refreshes it to branch tips.
- After a merge in a child repository, advance its submodule here through a pull request.
- Specifications name a library, never its version: versions live in manifests.

## Flow

```mermaid
flowchart LR
  Natives --> Contracts --> Services --> Presentation --> Adapters --> Facade --> Heads --> Demonstrations
```
