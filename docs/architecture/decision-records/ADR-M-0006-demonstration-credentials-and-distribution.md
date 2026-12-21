# ADR-M-0006 — Demonstration access and distribution

- **Status:** accepted
- **Date:** 2026-12-21
- **Deciders:** @rinzler78

## Context

The ecosystem is a portfolio demonstration and the owner will not pay for visitor usage of HERE or a Navigate agreement. Public applications should remain useful for prospects without consuming the owner's service quota.

## Decision

- Public demonstrations use synthetic data or test implementations where their layer supports them. Native bindings and wrappers use visitor-provided authorized HERE credentials for real interactions; upper-layer demos start with fake data and may enable a real provider with visitor credentials. The test data must not be captured HERE content distributed without permission.
- Keep runtime credentials separate from SDK acquisition credentials. Visitor credentials are session-scoped or explicitly stored by the visitor, never committed, logged or embedded as owner credentials. Server-side secrets stay server-side; web client keys must comply with HERE restrictions. Never proxy traffic through an owner-funded API key in public mode.
- Host the initial Rest and Blazor Server demonstrations together; the Navigation demonstration joins only if the guidance spike succeeds. Static WASM and DocFX go to GitHub Pages; every demonstration has an executable release artifact and gallery links to the channel appropriate for its project system. Xamarin is shipped as a signed artifact; modern mobile store eligibility is verified against the current requirements.

## Consequences

Some real native demonstrations cannot function without visitor credentials; their documentation and gallery explain the one-time SDK acquisition and runtime configuration. CI still uses separately authorized, non-public test credentials within configured usage limits. The paid-overage Base Plan requires monitoring and a stop policy for owner-funded integration activity. [HERE pricing](https://www.here.com/get-started/pricing) and [HERE SDK licenses](https://docs.here.com/here-sdk/docs/android-introduction-editions) inform these decisions.
