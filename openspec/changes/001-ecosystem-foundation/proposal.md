# 001 — Ecosystem foundation

- **Status:** draft (scope revised by accepted ADRs on 2026-12-21)
- **Date:** 2026-09-12
- **Author:** @rinzler78
- **Scope:** ecosystem-wide (all repositories)

## Why

The previous attempt at the `Here.Sdk.*` ecosystem stalled after four months with
nothing published on nuget.org, seven of nine repositories private, a governance
ADR contradicted by its own tooling twelve days after acceptance, and a release
pipeline that failed silently on its only tag. The root cause was not any single
defect: decisions were taken in isolation, recorded inconsistently, and never
reconciled against each other.

This proposal replaces the whole ecosystem from zero. Nothing of the existing
content survives. No package was ever published, so the identifiers start clean.

## What the ecosystem is for

It is a **commercial showcase**. It exists to prove .NET craft to prospects and
clients — not to solve a mapping need. Every arbitration is settled by *what does
this prove to a client*, never by *what is most modern*. That rule is why Xamarin
stays in scope: clients run Xamarin applications in production, and being able to
serve them is market proof.

## What changes

- **Initial scope: 18 repositories, 26 packages, 29 demonstration applications.**
  Conditional simulated guidance adds one repository, two packages and one demonstration
  after its spike, yielding a target of **19 repositories, 28 packages and 30 demonstrations**.
- A generic engineering toolkit — `Rinzler78.Templates` and `Rinzler78.Build` —
  extracted from the ecosystem and published on its own, with no mention of HERE.
- An eight-layer architecture in which a native wrapper references **only its own
  binding**, and standardisation is an adaptation layer placed above it, exposing a
  single multi-targeted façade in its own repository, separate from the adapters.
- HERE SDK **Explore only** within included Base Plan usage. First demonstrate
  search, routing, map display and maneuver instructions on the applicable targets.
  Simulated C# guidance follows a separate feasibility and permitted-use spike.
  Paid Navigate capabilities and the standalone `Core` repository leave the scope.
- Bind the licensed native SDK exhaustively before stable publication and integrate
  its binaries independently of lightweight NuGet packages, subject to the early
  acquisition and Swift interoperability spikes. Target .NET 10/11 libraries,
  .NET 11 modern applications after compatibility verification, and the final usable
  Xamarin toolchain with independently pinned HERE artifacts.
- Six presentation idioms driven by one neutral engine, each justified by an ADR in
  its own repository.
- A frozen Xamarin toolchain operated on a self-hosted runner, treated as a subject
  of demonstration rather than a liability.

## Impact

- **Destructive.** All existing repositories are archived (`git bundle --all`,
  plus issue and pull-request export) and then deleted. Archives are a safety net,
  not a source of reuse.
- **Two orders, not one.** Construction builds the native columns first and extracts
  the contracts from them; publication is strictly topological. Prerelease versions
  close the loop during extraction.
- **Incremental.** Each repository becomes public before its first conforming alpha
  release. Stable domain releases wait until the abstraction is extracted. The
  minimum toolchain precedes the first real binding; remaining cockpit capabilities
  follow independently when their prerequisites are available. GitHub Issues and
  Projects track work while bounded OpenSpec changes maintain durable requirements.
- **Neither Xamarin head can reach a public store.** Apple has required Xcode 16
  since 24 April 2025 and Google Play target API 36 since 31 August 2026; both
  exceed what the frozen chain produces. Both ship as signed release artifacts, with
  the cause dated in their `README.md`.
- **Autonomous orchestration.** An organization-owned GitHub App uses workload
  federation from a protected Meta workflow to reconcile NuGet and propagate
  dependencies without a permanent application key. Validate this capability in a
  pilot before transferring repositories or changing publication policies.
- **Public demonstration access.** Synthetic data is the default where the layer
  supports it. Native integration uses visitor-provided authorized HERE credentials,
  as do optional real providers in other demos. Test-only credentials and signing
  material are provisioned separately. No owner-funded public API calls.

## Accepted decisions

See the [ecosystem ADRs](../../../docs/architecture/decision-records/) for the
engineering, release, architecture, toolchain, presentation and distribution decisions.

## Affected capabilities

- `ecosystem-architecture` — ADDED
- `package-topology` — ADDED
- `coding-principles` — ADDED
- `demonstration` — ADDED
- `agent-harness` — ADDED
- `toolchain` — ADDED
- `secrets` — ADDED
- `release-flow` — ADDED
- `quality` — ADDED
- `testing` — ADDED
- `sdk-updates` — ADDED
- `openspec-methodology` — ADDED
