# ADR-M-0005 — Component design and presentation reuse

- **Status:** accepted
- **Date:** 2026-12-21
- **Deciders:** @rinzler78

## Context

The showcase is intended to demonstrate reuse between distinct presentation architectures. Existing blanket rules for all interfaces, all package registrations and all primitive doubles conflicted with actual binding and wrapper responsibilities.

## Decision

- Require idiomatic C# for authored wrapper and higher-level APIs, while preserving the original native interop signatures in bindings.
- Dependency injection applies to services. Supply registration extensions only for packages providing services; contracts, value objects and raw bindings have no such requirement. Component lifetimes are documented and applications compose them. Container-owned singleton lifetimes are allowed; avoid application-owned static mutable singleton patterns and service locators.
- Use interfaces when they model actual architectural boundaries, capabilities, external dependencies or substitutable collaborators. Use concrete internal types where suitable.
- Use value objects for quantities, units and domain invariants. Technical scalar values may use primitives. The build policy must enforce the meaningful distinction and must not blanket-reject every double in authored public APIs.
- Extract portable wrapper behavior to an internal portable project where needed, unit test it independently, and exercise the real native link and lifecycle with integration tests.
- Share a HERE-oriented presentation engine exposing immutable state and cancellable intents where applicable. MVC, MVP, MVVM, UDF and Blazor adapt the same state and intents using their own presentation patterns and platform controls.

- Compose search, routing and rendering providers independently. Each provider owns its state and lifecycle. Presentation may observe immutable projections of map state and issue intents without owning a second authoritative copy.
- Place an optional map synchronizer in `Standard`. It can connect multiple rendering providers, propagate all mutually supported functional map state and interactions in both directions, and be disabled while providers continue independently. On reactivation, the most recently manipulated provider supplies the reference state. Suppress feedback loops, detach subscriptions on disposal and preserve transferable state when replacing a renderer. Provider-specific unsupported state remains local.
- Authored common service contracts return typed outcomes for expected operational failures (including quota, unavailable results and rejected requests). Unexpected technical failure uses exceptions; cancellation follows the established asynchronous contract. Bindings preserve native error semantics.
- Evolve common contracts with HERE capabilities and apply the established SemVer policy. Expose available platform-specific capabilities through specialized optional interfaces registered only by supporting providers, resolved through the application's DI composition. Do not fabricate unsupported capabilities.
- Share deterministic conformance fixtures and contract suites across providers, adding provider-specific tests and applicable real-platform evidence.

## Consequences

This retains the architectural demonstrations without forcing artificial interfaces and a generic UI framework. Actual analyzer behavior and Toolkit gates require changes and tests. The rendering contract stays separate from presentation mechanisms.
