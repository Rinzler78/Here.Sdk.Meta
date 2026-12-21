# ADR-M-0003 — Ecosystem topology and capability scope

- **Status:** accepted
- **Date:** 2026-12-21
- **Deciders:** @rinzler78

## Context

The goal is a commercial .NET showcase without purchasing a HERE Navigate subscription. The prior catalogue mixed layer assignments, included a generic Core repository with no established second consumer, and claimed native-only offline and navigation features.

## Decision

- Retain eight layers and independent repositories by layer and package family. Separate `Here.Sdk.Standard.Adapters` (Android, iOS, JavaScript adapters) from the `Here.Sdk.Standard` façade. Keep `Common` in the contracts layer.
- Use the existing HERE SDK Explore edition, with APIs within included Base Plan usage. Exclude paid Navigate, offline operations and HERE-specific positioning. Remove `Abstractions.Offline` and `Core`: REST-specific authentication, resilience, HTTP caching and logging belong to `Rest`, SDK lifecycle to wrappers, and application configuration to the application.
- Add `Abstractions.Rendering` alongside the common service contracts. The map is a functional abstraction shared by Android, iOS and Web: camera, zoom, layers, markers, route geometry, gestures, events and position indicator where supported. Native and Web controls realize the contract separately. The portable REST fallback carries no renderer.
- Initial scope is address search, route calculation, route display where the layer supports rendering, and route instructions. Later simulated C# guidance (`Navigation` and `Abstractions.Navigation`) is conditional on a separate feasibility and permitted-use spike. The initial catalogue contains 18 repositories, 26 packages and 29 demonstrations. Including conditional guidance, the target catalogue contains 19 repositories, 28 packages and 30 demonstrations.
- Catalogue containment covers `Rinzler78.Here.Sdk.*` and the two exact Toolkit package IDs; the HERE non-affiliation notice applies to HERE packages only.

## Consequences

Remove superseded planned work explicitly from the active backlog while preserving historical identifiers. Actual compiled capabilities, especially on different generations, guide the interfaces extracted from native implementations. The optional guidance design remains uncommitted pending the spike. [HERE SDK editions](https://docs.here.com/here-sdk/docs/android-introduction-editions) and [Base Plan restrictions](https://www.here.com/get-started/pricing/base-plan-restrictions) establish the scope of the initial integration.
