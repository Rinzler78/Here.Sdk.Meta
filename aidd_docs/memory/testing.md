# Testing

## Layers

| Change | Test |
| --- | --- |
| Specification or runbook | Review against the spec and its scenarios. |
| Orchestrator logic, once it exists | Unit tests, as the specification requires. |

## Conventions

- Unit tests target a portable runtime and never need a device, an emulator or a simulator.
- One test framework across the ecosystem: xUnit v3.
- Test portable wrapper behavior in internal portable projects and validate real native linking, callbacks and lifecycle in integration tests. P.1/P.2 gate binding acquisition and interoperability and P.3 gates optional simulated guidance.
- Meta is exempt from coverage, mutation, trimming and API-documentation gates, because it has no public assembly.
- Pre-merge checks cover changed code and affected dependents; the full grid runs after merging to develop and during release promotion. TDD uses green commits and counterfactual CI verification; diff mutation has a fixed 70% floor and an 85% target, and coverage excludes generated or behaviorless constructs deterministically.
