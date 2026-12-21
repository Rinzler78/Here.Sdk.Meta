# ADR-M-0002 — Autonomous dependency propagation and publishing

- **Status:** accepted
- **Date:** 2026-12-21
- **Deciders:** @rinzler78

## Context

The initial cascade relied on publisher dispatches and an unresolved shared identity. The owner requires autonomous operation without recurring manual key renewal. The repositories are currently owned by a personal GitHub account.

## Decision

- Make a repository public and protected before its first conforming alpha. Stable domain publication waits for the extraction of its initial contract scope.
- Keep per-repository keyless NuGet trusted publishing from signed tags. Meta's central GitHub App only propagates dependencies.
- Plan a free GitHub organization and a protected central workflow using GitHub App workload federation. Obtain short-lived installation tokens on demand, with narrowly scoped permissions.
- Meta periodically reconciles registry, dependency manifests, issues and pull requests. Reconstruct progress from these sources; deduplicate writes, prevent downgrades, recover partial failures and serialize conflicting consumer changes. Block only transitive dependents of a failed node.
- Each consumer regenerates its own lockfiles. Prove the central authentication and consumer check-trigger path in a scratch repository before production transfer or automated propagation.

## Consequences

No migration or publication has taken place as a result of this ADR. Verify Copilot bot review billing, NuGet policies tied to repository/owner identities, trust constraints and the current public-preview availability of GitHub App OIDC. Reconciliation may be delayed by scheduled workflow delivery; retain a manual re-run path. See [GitHub workload federation](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/workload-federation-in-github-apps) and [NuGet trusted publishing](https://learn.microsoft.com/nuget/nuget-org/trusted-publishing).
