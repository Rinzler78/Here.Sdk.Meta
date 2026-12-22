# ADR-M-0001 — Engineering gates and work tracking

- **Status:** accepted
- **Date:** 2026-12-21
- **Deciders:** @rinzler78

## Context

The initial foundation specification required red commits despite blocking pre-commit tests, full pre-merge grids and a separate OpenSpec task ledger. The owner arbitrated these conflicts during the December 2026 audit.

## Decision

- Use test-first development and green commits. Verify regression sensitivity in CI by running new or changed tests against the previous production behavior. Do not claim that this counterfactual alone proves the order of historical edits.
- Run differential checks before merging, the full grid after integration on `develop`, and the complete release grid before publishing.
- Require a fixed 70% diff mutation threshold, target 85% on diff and full runs; compare full runs only with full runs. Exclude generated and behaviorless coverage constructs by deterministic, tested criteria.
- Keep OpenSpec for bounded, durable capability changes, GitHub Issues as authoritative work status and GitHub Projects as roadmap. Separate delivered implementation from pending acceptance evidence.
- Follow Git Flow with feature squash merges and release/hotfix merge commits. Release branches originate from `develop`, hotfixes from `master`; merge releases and hotfixes into `master` and return their changes to the integration lineage. Signed tags on `master` publish.
- Expose a uniform repository-local Bash tooling facade for environment setup, restore, build, run, test, packaging, publishing and the other standard verbs. Scripts are independently executable, expose named functions and use sourcing for internal composition in one shell, with guarded entry points and preserved exit statuses. CI uses the same scripts as local development.
- Develop the minimum conforming harness before binding implementation; evolve the toolkit and cockpit as real consumers prove the requirements.

## Consequences

The existing historical task IDs and evidence remain available for migration. Current Toolkit behavior requires follow-up changes, acceptance canaries and a controlled release. The protected-branch merge policy must allow back-merges; enforce source-aware transitions. See [Git Flow](https://nvie.com/posts/a-successful-git-branching-model/) and [GitHub merge protection](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches#require-linear-history).
