# Here.Sdk.Meta

The orchestration cockpit of the `Here.Sdk.*` ecosystem — a .NET wrapper family
around the HERE SDK 4.x, built as a demonstration of .NET craft across generations of the platform, from Xamarin to .NET 11, subject to
compatibility validation.

This repository publishes no package. It holds the ecosystem-level specification,
the realisation order, and the five obligations that make a cockpit something other
than documentation.

## What the ecosystem is

The initial scope comprises eighteen repositories, twenty-six packages and
twenty-nine demonstration applications. The conditional guidance extension brings
the target to nineteen repositories, twenty-eight packages and thirty demonstrations.
One canonical journey — search an address, calculate a route, display it and show
instructions — is demonstrated according to each layer’s capabilities.

Three native columns stand alone and reference nothing but their own binding:
Android, iOS, and the HERE Maps API for JavaScript. The binding projects integrate
the existing HERE SDK Explore; the wrappers own native lifecycle and idiomatic C#
interfaces. Standardisation is an adaptation layer above them, exposing a single
multi-targeted façade and a shared functional rendering contract. Simulated C#
guidance is deferred pending a feasibility spike. Public demonstrations use synthetic
data where possible and visitor-provided credentials for real HERE interactions.

Two generations coexist deliberately. The Xamarin chain is frozen, operated on a
self-hosted runner with a pinned Xcode, and treated as a subject of demonstration
rather than a liability — neither Xamarin head can reach a public store, and the
specification says so and explains why.

## The five obligations of the cockpit

1. **The release cascade** — Meta periodically reconciles NuGet and GitHub, opening
   bump pull requests only when their dependencies are restorable. Independent
   branches continue when another branch is blocked.
2. **Nightly integration from sources** — the whole graph built with each repository
   against the others' `develop`, which is the only mechanism that catches an API
   break before it reaches nuget.org. No repository's own pipeline can see it.
3. **The aggregated board and the demonstration gallery.**
4. **The ecosystem audit** — one nightly job checking catalogue containment,
   demonstration coverage, issue-status evidence, ADR integrity, harness drift, and version
   literals that escaped into specifications.
5. **Ecosystem-level decision records**, including the one that argues the
   poly-repository choice. Without it, a cockpit reads as a cure for a self-inflicted
   disease.

## Layout

    openspec/changes/   the specification, as OpenSpec change proposals
    docs/architecture/decision-records/  accepted ecosystem decisions
    docs/runbooks/      procedures carried out outside any tree — forge settings,
                        registry policies — written down the first time they are done
    repos/              every repository of the ecosystem, as a git submodule

`docs/runbooks/nuget-publication.md` gives a repository the right to publish: its forge
settings, its `release` environment, and its keyless nuget.org policy, with the traps
the first repository met.

Submodules track `develop`. The commit a submodule pins is a bootstrap default, not
a dependency: the nightly refreshes them to the tips before building, because a pin
that is never refreshed turns the job designed to catch drift into a job that
reproduces it.

    git clone --recurse-submodules https://github.com/Rinzler78/Here.Sdk.Meta.git

## Status

Phase 0 of `001-ecosystem-foundation` is complete. The toolkit and templates exist;
their latest implemented build changes still require publication and deferred
acceptance checks. The foundation plan is being split into independently deliverable
changes, with GitHub Issues and Projects tracking progress after migration. The
initial binding is the first consumer of the minimum conforming toolchain. Early
spikes investigate native SDK acquisition, lightweight NuGet integration and Swift
interop before the binding architecture is finalized.

Read `openspec/changes/001-ecosystem-foundation/proposal.md` for what is being built
and why, and `design.md` for the reasoning behind the decisions, including the
alternatives that were rejected and what each of them would have cost.

## Licence

MIT.

Not affiliated with, endorsed by, or supported by HERE Technologies. Consumers must
obtain their own HERE credentials and comply with the applicable HERE Platform Terms
independently.
