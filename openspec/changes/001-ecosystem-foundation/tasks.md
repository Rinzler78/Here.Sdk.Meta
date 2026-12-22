# Tasks — 001 Ecosystem foundation

This checklist records the original realisation plan and its implementation evidence.
The amended order below is a migration input for GitHub Issues and Projects (M.1).
Cancelled unstarted tasks retain unchecked historical IDs and an explicit cancellation
marker; deferred guidance tasks remain unchecked and conditional on P.3.
Once migrated, GitHub is authoritative for task status, and OpenSpec retains durable
requirements, scenarios and small capability changes rather than a parallel backlog.
Checked historical boxes attest the recorded work, with separate open acceptance
where required. They do not assert conformity with the amended policy.

Construction starts with the native bindings and extracts contracts from them.
Publication remains topological. Each repository stays private while preparing its
first release, then becomes public once conforming, before publishing its first alpha.
Stable versions follow completion of extraction. Initial scope is eighteen repositories,
twenty-six packages and twenty-nine demonstrations, using HERE Explore and the free
quota for route calculation, route display and instructions. The conditional target
is nineteen repositories, twenty-eight packages and thirty demonstrations, adding
Navigation and Abstractions.Navigation only after P.3 establishes permission and
feasibility. No Navigate edition, offline maps or HERE Positioning.

The sections below state release and construction prerequisites. Numbered identifiers
are stable references to the original plan; their numbers no longer impose a serial
execution order. Independent work continues, and a dependency blocks only the work
that needs it. Each issue records its deliverable, explicit dependencies and acceptance
proof. Hardware, portal and store actions remain owner prerequisites where applicable.
Use conforming generated repositories, green CI, architectural ADRs, declared coverage
and trimming contracts for assembly projects, and relevant capability demos and DocFX.
Authorized private integration credentials are supplied before the consuming test.
Public demonstrations use visitor-provided native credentials or fake data as
appropriate, never the maintainer’s credentials. Use public scratch repositories with synthetic data for forge tests;
production publication uses scoped organisation OIDC after the migration pilot.

## Historical phase 0 — Archive and reset

- [x] 0.1 `git bundle --all` for each of the nine existing GitHub repositories.
      The local `Here.Sdk.Blazor` directory was never a repository and had no remote;
      it held an OpenSpec tree and a pre-commit configuration

- [x] 0.2 Export issues, pull requests and releases via `gh` for each repository

- [x] 0.3 Present the destruction inventory for explicit authorisation

- [x] 0.4 Delete the GitHub repositories — **irreversible**

- [x] 0.5 Empty the local `Here.Sdk.Meta` directory of everything except
      `openspec/changes/001-ecosystem-foundation/`, the seed of the new cockpit;
      remove `.git` and re-initialise. The four condemned proposals go with the rest.

- [x] 0.6 Verify no identifier of `package-topology` is taken by another owner on nuget.org

## Historical phase 1 — Toolkit implementation evidence

- [x] 1.1 `Rinzler78.Toolkit` — harness written by hand, domain-agnostic

- [x] 1.2 `Rinzler78.Build` — props/targets, domain-agnostic: named target
      framework sets, analysers, `TreatWarningsAsErrors`, deterministic build,
      `ContinuousIntegrationBuild` following the environment, SourceLink, `.snupkg`
      symbols, XML documentation with `CS1591` as error, `<RinzlerTrimContract>`,
      `<RinzlerCoverageContract>`, and the mechanisms the domain declares against —
      layer vocabulary and validation, forbidden dependencies, required analysers,
      required description fragment. A project declaring no policy builds

- [x] 1.3 `Rinzler78.Templates` — `rinzler-lib`, `rinzler-binding`, `rinzler-app`,
      each expanding: `CLAUDE.md` and `AGENTS.md` with the agreement check,
      `.claude/settings.json` with the `PreToolUse` Bash guard and the `PostToolUse`
      format hook,
      `.pre-commit-config.yaml` with the four blocking checks per language —
      vulnerability scan, dependency freshness, linter and formatter, and `cspell`
      with `language: en` over the whole tree — `mise.toml` and the `setup-env`
      script with its non-mutating `--check` mode,
      `Directory.Packages.props` and lock files with `--locked-mode` in CI,
      a `README.md` with the required sections and the check that keeps it true,
      `.github/ISSUE_TEMPLATE/` with two forms, the labels, the tag-driven release workflow
      and its tag check, MinVer, the `lockfile-sync` workflow, the forge provisioning
      script, the script facade,
      and a `net10.0` xUnit test project at `tests/<PackageId>.Tests` — the
      single test framework of the ecosystem, no project targeting a platform
      moniker — wired to `AwesomeAssertions`, `NSubstitute` and
      `NSubstitute.Analyzers.CSharp`. The three templates SHALL share one physical
      copy of the harness, each `.template.config` sourcing the shared directory,
      and SHALL declare their seed files in the template itself. Three gates —
      `pre-commit`, `pre-push`, `pre-merge-commit` — each running what it can afford,
      with change-scoped test selection on the commit gate. `Rinzler78.Build` is
      consumed as an **MSBuild project SDK**, pinned in `global.json`: a package
      reference cannot deliver a named target-framework set, because restore needs
      TargetFrameworks before the package's props exist
      What `agent-harness` and `release-flow` require beyond this list is produced by
      1.6a to 1.11e.

- [x] 1.4 Regenerate the Toolkit harness from its own template; assert byte identity
      for every harness file, and presence only for the files the template declares
      as seeds — the README, the entry points, the solution, the central versions,
      the dictionary and the scaffold, whose content is repository-specific by
      construction

- [x] 1.5 Forge settings of `Rinzler78.Toolkit`, applied by `scripts/_provision-forge.sh`:
      a read-only workflow token that cannot approve pull requests, the `release`
      environment admitting tags `v*` only, `develop` and `master` rulesets, immutable
      tags `v*` created by administrators only. Applied on 2026-09-26, the hand-made
      ruleset and the branch the previous, bot-driven release flow left behind removed
      Historical configuration; reconfigure after the organisation migration.

- [x] 1.6 Publish the toolchain packages keylessly. `Rinzler78.Build` and
      `Rinzler78.Templates` were first published on 2026-09-24 through the previous,
      bot-driven release flow, since replaced; the next patch was published on 2026-09-27 from
      a signed tag. The procedure and its traps are in
      `docs/runbooks/nuget-publication.md`
      Historical publication evidence; repeat the OIDC validation after the organisation migration.

- [x] 1.6a Vendor the sixteen skills of `agent-harness` from their public upstream
      into `.agents/skills/` and `.claude/skills/` of `Rinzler78.Toolkit`, and into the
      three templates through the shared harness directory (Toolkit issue #1, closed by
      its pull request #19). Thirteen come from `mattpocock/skills` and three from
      `obra/superpowers`, each pinned to a full commit in `scripts/skills.manifest`;
      `scripts/sync-skills.sh` refreshes them and commits the result, and the check
      `skills-are-vendored` keeps both directories identical. `resolving-merge-conflicts`
      is not vendored: its upstream removed it in v1.3.0, so the set is sixteen

- [x] 1.7 `Rinzler78.Templates` — release check for packages with no public API surface,
      the toolchain's props/targets packages and template pack. `release.yml` runs
      `scripts/_release-version.sh` after the tag check and before any credential: it
      refuses a tag whose version disagrees with the Conventional Commits since the last
      stable tag (`!` or a `BREAKING CHANGE` footer breaking, a minor before 1.0.0;
      `feat` minor; `fix` and `perf` patch; other types no effect; the strongest effect
      deciding; no release for a range with none), requires the annotated tag's message
      to carry each deciding commit, and accepts 1.0.0 after a 0.x version only when the
      message names a file of the tagged commit declaring the surface stable. A
      repository that tracks a `PublicAPI.Shipped.txt` is left to 1.9. Delivered by
      `Rinzler78.Toolkit` pull request #20

- [x] 1.8 `Rinzler78.Templates` — Stryker.NET wired to the diff on every pull request and
      in full nightly on the portable libraries, break threshold 70 %, target 85 %.
      `scripts/mutation.sh` skips a project declaring `RinzlerCoverageContract` Exempt,
      as a binding must, and a repository without an assembly carries no mutation
      job: only `rinzler-lib` ships `mutation.yml`. The nightly records the scores and a
      shields.io badge on an orphan `badges` branch; the diff run takes the project's
      full-run score from it as its floor, so the diff score never regresses. Delivered
      by `Rinzler78.Toolkit` pull request #21.
      Not yet exercised: the workflow on GitHub, which runs first on a regenerated
      repository (1.11f and the extraction repositories); the badge renders only for a
      public repository (10.1), and the README embed is left to each repository
      Historical implementation evidence only; current acceptance remains open in 1.8g.
      The dynamic differential floor described above is superseded by 1.8g.

- [x] 1.8a Reconcile the trimming vocabulary: `quality` names `Committed`, `Analyzed`
      and `OutOfScope`, while `Rinzler78.Build` validated `OutOfScope`, `Trimmable` and
      `AotCompatible`. The specification wins, by ADR 0002 in `Meta`: `Rinzler78.Build`
      now takes the three values, `Committed` marking `IsTrimmable` from `net6.0` and
      `IsAotCompatible` from `net7.0`, `Analyzed` running the trim analyser and marking
      nothing. Delivered by `Rinzler78.Toolkit` pull request #22.
      A change in `Rinzler78.Build` is published by 1.8f
      Published-consumer acceptance remains open in 1.8f.

- [x] 1.8b `Rinzler78.Templates` — the coverage gate: the floor per project, the diff
      coverage on a pull request.
      Done when: a scratch project under the floor fails its pull request.
      Proven for the gate: a regenerated library with untested code fails it, tested it
      holds. The pull-request step of `ci.yml` is in the template and ran on the
      Toolkit itself; its first run in a generated repository is 1.11f.
      `coverage.sh --gate [--since <revision>]` holds each project to its contract:
      90 % of lines and branches when `Enforced`, the `RinzlerCoverageFloor` it declares
      when `Reduced`, nothing when `Exempt`, and 95 % of the changed lines on a diff.
      A report of another checkout is refused, never read as nothing to cover.
      Delivered by `Rinzler78.Toolkit` pull request #23. The check that a `Reduced` or
      `Exempt` project cites an ADR is 1.8e
      Historical implementation evidence only; current acceptance remains open in 1.8h.

- [x] 1.8c `Rinzler78.Templates` — the `Committed` trimming measurement written to the
      `README.md`, and the full gate on a pull request into `master`: AOT, measured
      sizes posted on the pull request.
      The pull request into `master` also runs the UI and end-to-end tests of 8.3 and 8.4
      once they exist; adding them to that pull request is the work of those tasks.
      Done when: a scratch `Committed` library posts its sizes, and a size regression
      fails the promotion pull request; checked against a locally packed `Rinzler78.Build`
      until 1.8f publishes it.
      Proven on a regenerated `Committed` library with a locally packed `Rinzler78.Build`:
      `scripts/trimming.sh --write --aot` records the sizes, `--check --aot` holds under a
      locked restore, and a change that makes the application reach most of the library
      fails with "the marked library weighs 30720 bytes, 5120 recorded". The
      `trimming.yml` of the library template, which restores locked, compiles ahead of
      time, runs the check and posts the sizes, has not run on GitHub: its first run in a
      generated repository is 1.11f. The measure is the trimmed managed payload in
      `TrimMode` partial, not a WASM payload or an IPA, and it is recorded by a local
      `--write`; `quality` says so. Delivered by `Rinzler78.Toolkit` pull request #24
      Historical implementation evidence only; current acceptance remains open in 1.8i.

- [x] 1.8d `Rinzler78.Templates` and `Rinzler78.Build` — the Release and Debug
      optimisation properties of `toolchain`: Debug unoptimised with full symbols,
      Release with every optimisation the project supports (R8, AOT, LLVM, WASM AOT,
      Brotli), the costly ones never on a feature-branch pull request, and `AndroidFastDeploymentType`.
      The `Rinzler78.Build` part is published by 1.8f.
      Done when: a scratch project's Debug build is unoptimised, its Release build
      enables them, and a feature-branch build skips the costly ones; checked against a
      locally packed `Rinzler78.Build` until 1.8f publishes it.
      Proven by evaluating the properties of a scratch project for each platform
      (Android, Xamarin.Android, iOS, Xamarin.iOS, Blazor WebAssembly, server) in Debug
      and Release, with and without `RinzlerCostlyOptimisations`: no platform workload
      is installed, so nothing was compiled, and the first real application build is
      1.11f. The specification named `AndroidFastDeploymentType=AssembliesOnly`, which is
      not a value; it takes `Assemblies`, and only on Xamarin.Android, so `toolchain`
      is corrected. The generated `ci.yml` turns the costly ones off unless the pull
      request targets `master`; the library pull requests do not package an application,
      so they take effect where one is built. Delivered by `Rinzler78.Toolkit` pull
      request #25
      Historical implementation evidence only; current acceptance remains open in 1.8j.

- [x] 1.8e `Rinzler78.Build` — the generic mechanisms `Here.Sdk.Build` (1.13) declares
      against, which Build lacks today: a required README fragment, a rule that no
      `ProjectReference` crosses a repository boundary, a check failing a bare
      `double` in the public API of a layer that owns its surface, and an architecture
      check on the compiled assemblies, a suppression without a written justification, a Reduced or Exempt coverage contract
      without an ADR, detected by a project property naming the ADR file (excepted by `quality`
      for a project shipping no package: a test project, a trimming application), and
      the named platform target-framework sets `package-topology` requires (Xamarin
      monikers, `-android`, `-ios`, Windows, Mac Catalyst), besides the
      `PackageReference` check it has.
      Done when: a scratch consumer violating each fails the build, and a project
      declaring no policy still builds.
      Proven by scratch consumers, one per rule, each refused with a message naming the
      file, rule or reference, and by one end-to-end build against the packed
      `Rinzler78.Build`. The two checks on compiled output read assembly metadata through
      a precompiled MSBuild task shipped under `build/tasks/`, not a Roslyn analyser: no
      compiler version to match on the Xamarin heads. A bare `double` is refused anywhere
      in the signature of a public or protected member, generics, tuples and arrays
      included, except in the types and namespaces a layer allows; the forbidden
      references are the layer's `RinzlerForbiddenDependency` names, read from the
      assembly's own references. The exemption from the ADR rule is widened from test
      projects to every project shipping no package, because the trimming application
      of 1.8c is `Exempt` without being a test project; `quality` says so. Not proven:
      the task has not loaded under Visual Studio MSBuild or Mono, the hosts of the
      Xamarin heads, so 1.8f owns that check. Delivered by `Rinzler78.Toolkit` pull
      requests #26, #27 and #28
      Legacy-host acceptance remains open in 2.3a.

## Early feasibility spikes — before binding or package design

First partial evidence (2026-12-21): [feasibility report and synthetic canaries](../../../docs/architecture/spikes/2026-12-21-feasibility.md). All four acceptance gates remain open.

- [ ] P.1 Prove native SDK acquisition and lightweight binding package delivery. For Android, test authenticated acquisition from the documented [HERE Artifactory Maven repository](https://docs.here.com/here-sdk/docs/android-integrate-here-sdk), including separately pinned Explore versions and licences needed by the modern and frozen targets. For iOS, investigate the normal authorized download flow at [HERE SDK portal](https://platform.here.com/portal/sdk), including supported API, CLI or documented token exchange. The [iOS integration guide](https://docs.here.com/here-sdk/docs/ios-integrate-here-sdk) currently describes manual retrieval. Establish whether an authenticated non-interactive download can be implemented with no embedded credentials; record the endpoint and authentication evidence only if verified. Exercise a local or CI cold-cache build, warm-cache offline build, checksum mismatch, missing credential failure, direct and indirect NuGet consumption, and native linking on .NET and Xamarin for each supported target. Target a `.nupkg` without native SDK binaries, inspect its contents and prove that the native SDK binary is absent while the final application includes the required licensed native resources and notices. If the official iOS acquisition cannot be automated, compare a maintainer-supplied licensed archive in a local or authorized private cache with other supported options before choosing. Confirm permission to distribute the managed projection separately from the native archive and the customer's SDK entitlement. No production package or portal permission change is required for the spike.
      Done when: measured consumer examples, package contents and a decision record establish which acquisition and packaging mechanism is supported for each generation; 2.5 and 2.8 depend on this result. The public documentation and Artifactory authentication are identified; the portal's actual iOS download request is not yet captured.

- [ ] P.2 Prove the iOS native interop mechanism before defining the binding architecture. HERE's [iOS best practices](https://docs.here.com/here-sdk/docs/ios-key-concepts) state that its Swift API is not available through Objective-C directly. Compare a Swift bridge exposing Objective-C-compatible or C entry points with modern .NET Swift ABI interop. Validate a map view, object lifecycle, an asynchronous callback, cancellation where available and native linking on the intended modern and frozen SDK/toolchain combinations. Establish an exhaustive Explore API projection and per-version baseline strategy from the selected public interface, recording any intentional exclusions with justification. Do not assume direct Objective Sharpie can parse the original HERE framework.
      Done when: both intended generations have a working minimal consumer (or a precisely evidenced compatibility limitation), and the chosen interop design and baseline source are recorded before 2.5/2.6.

- [ ] P.3 Independent guidance spike, not a prerequisite of initial routing. Confirm from HERE terms and documentation that the Base Plan/free quota permits the intended simulated-GPS guidance, route and reroute use. Prove a minimal C# prototype using simulated recorded positions, instructions and local progression without Navigate edition, offline maps, HERE Positioning or a paid SDK. Record usage and quota, accuracy limits, licensing evidence and a go/no-go ADR.
      Done when: permission and the simulated-GPS behavior are evidenced; only a positive decision opens the deferred `Abstractions.Navigation` and `Navigation` implementation. A negative decision leaves initial routing complete at eighteen repositories, twenty-six packages and twenty-nine demonstrations.

- [ ] P.4 Modern and frozen toolchain canary. Validate the .NET 10/11 library matrix and .NET 11 modern application builds on the actual available platform workloads before selecting their targets. Use the 1.10l provisioning contract to eliminate missing installable tools as a cause of failure. Keep the modern application target at .NET 10 on a platform only if the provisioned .NET 11 canary still fails or its host is incompatible; record the reason and retry independently. Freeze Xamarin.Android 13.2.2 at compile API 33 (target API 34 only if supported), the final Xamarin.iOS release compatible with pinned Xcode 15, and Xamarin.Forms 5.0.0.2612; pin separate modern and legacy Explore SDK artefacts through P.1/P.2.
      Done when: each host/toolchain and compatible artefact is evidenced, an unsupported optimisation is not required, and the supported target canary builds and launches. Individual modern or frozen platform failures block only that target.

## Planning and organisation migration

- [ ] M.1 Migrate this backlog into GitHub Issues and the organisation Project. Preserve every historical identifier, acceptance criterion, completed implementation and proof link; separate open acceptance from implementation, reconcile the linked pull requests and releases, and record blocked dependencies as issue relations. Split the broad change into small OpenSpec capability changes, retaining the durable requirements and ADRs. After migration, issue status and Project views are authoritative and this file is historical migration evidence.
      Done when: all 125 legacy identifiers and the new tasks below have a unique issue or an explicitly linked historical record, each pending acceptance is open, and the original evidence remains retrievable. No remote migration has been executed by this amendment.

- [ ] M.2 Create or select the free GitHub organisation and plan transfer of Meta, Toolkit and their repository settings, preserving issue/PR links, tags, submodule URLs and remotes. First prove the release-branch workflow and a scratch GitHub App/OIDC dependency propagation pilot in the intended organisation, together with per-repository NuGet trusted publishing; check exact policy capacity and scope needed by the existing package owners. Validate organisation permissions, Actions, Copilot configuration, required checks and public repository rulesets before production transfer. On transfer, reconfigure NuGet trusted-publishing policies for the new repository owners, verify the identities and redirects, and record the account/portal steps for the maintainer.
      Done when: the pilot runs from the intended owner and workflow identity, the old policy and new policy transition is recorded, and transferred repositories' forge settings, redirects and links are verified. No transfer or policy change has been executed by this amendment.

- [ ] 1.12a Record the public-from-first-conforming-alpha policy: extraction repositories can remain private during preparation, but flip public after conformity checks and before their first alpha publication; apply public rulesets, environment and Pages as applicable at that transition. Never weaken the nuget.org trusted-publishing policy for a private extraction release.
      Done when: the ADR, specification and runbook agree, and the public-release canary refuses a nonconforming or private publisher.

## Minimum harness and release bootstrap

P.1, P.2, P.3 and P.4 can begin independently of Toolkit completion. Complete the authorized acquisition credential prerequisite in 2.4 before any live download or call. P.1 supplies the iOS SDK artefacts for the real P.2 bridge tests; P.1 and P.4 jointly determine compatible pins. P.3 does not block initial routing. M.2 requires the scratch release-branch and identity pilots before production transfer and the next production tag. The minimal reconciler (1.22) may run independently of the full orchestrator skeleton and starts before 1.8f. The local Mono legacy canary precedes 1.8f; full cross-platform application validation remains separate. Only checks applicable to the first binding and its publishing path must be operational before 1.11f/1.14.
- [ ] 1.8k Align the generated harness and Toolkit with Git Flow and the CI grid: feature PRs squash into develop; release branches promote by merge to master and merge back into develop, as do hotfixes. Every committed snapshot is green, with counterfactual red demonstrated separately by the tests run without the implementation. Pre-merge runs the differential grid, develop post-merge runs the full grid, and promotion runs the full grid.
      Done when: scratch feature, release and hotfix PRs exercise the merge routes and back-merges without history rewriting; the negative test is demonstrably red without its fix and each actual commit is green.

- [ ] 1.11c Define and provision the least-privilege organisation GitHub App identity for central Meta reconciliation: read package/repository metadata, create dependency bump PRs only in consumers, and regenerate their lockfiles with their own workflow identity. Record the chosen identity, permissions, lifetime, rotation and audit in an ADR. Each publishing repository uses its own nuget.org OIDC trusted-publishing policy; Meta's GitHub App/OIDC identity is solely for dependency propagation, with no registry publication grant.
      Done when: a scratch graph proves permitted bump operations and refuses operations beyond the recorded scope.

- [ ] 1.20 Meta catalogue: schema and validation for the initial 18 repositories, 26 packages and 29 demonstrations, plus the conditional target of 19 repositories, 28 packages and 30 demonstrations after P.3. Track bundle identifiers, package-level layers, capabilities and declared dependency edges. Distinguish the `Here.Sdk.Standard.Adapters` repository from the `Here.Sdk.Standard` façade, and rendering from the service contracts. `Common` is layer 3; `Core` and offline capabilities are cancelled.
      Done when: both scoped graphs validate; the initial topological order excludes deferred guidance and the conditional graph adds only the approved items.

- [ ] 1.22 Minimal central NuGet reconciliation, available before the next Toolkit publication. Periodically discover published versions of known package IDs from nuget.org, poll until restorable, reconstruct pending work from the registry, GitHub Issues and pull requests, and support replay on restart without an authoritative cascade ledger. No per-repository dispatch.
      Done when: a published Toolkit version is discovered once despite duplicate observations, held until restorable and recoverable after an interruption, without requiring the full cockpit or downstream repositories.

- [ ] 2.3a Legacy compatibility canary before 1.8f. Confirm the precompiled 1.8e MSBuild task actually loads under the available local Mono MSBuild host, independently of the complete platform suite. The audit confirmed `msbuild -version` resolves to Mono MSBuild 16.10.1; actually running the task remains pending. Reproduce on the real Xamarin host when its build runs.
      Done when: the existing 1.8e historical bare-double checker loads and executes on the legacy host, rejecting its seeded fixture; record exact host/version and output.

- [ ] 1.8f Publish `Rinzler78.Build` carrying 1.8a, 1.8d and 1.8e through the validated per-repository NuGet trusted-publishing policy, then bump its pin in the template's `global.json`. Every Toolkit tag publishes both packages at its version. Requires M.2, 1.22 and 2.3a before the tag; the local Mono canary does not wait for the full Xamarin runners.
      Done when: the published pin resolves from nuget.org, a regenerated consumer builds against it and its published Build validates the three trim contracts. Full trimming, optimisation and mutation acceptance are the separate tasks 1.8g–1.8j.

- [ ] 1.9 `Rinzler78.Templates` — release check asserting the published version matches
      the `PublicAPI.Unshipped.txt` diff — an empty diff a patch, an additive diff a
      minor, a removed or reshaped member a major, or a minor before 1.0.0, whatever
      the commit prefix says — with one exception: 1.0.0 after a 0.x version is
      accepted when, and only when, the ADR declaring the public surface stable
      exists, whatever the diff. The tag-message evidence and the 1.0.0 exception are the
      rules of 1.7, which this check consumes rather than repeats.
      Done when: a scratch library with a public API refuses the three wrong
      outcomes, and the check precedes the first prerelease of any package with a public API

- [ ] 1.10 `Rinzler78.Templates` — opt-in `tests/<PackageId>.IntegrationTests`, separate from unit tests, selected for `Rest`, the three binding repositories and, conditionally, `Navigation` after P.3. Tests with authorized private credentials obey the Explore/free-quota limit; absent credentials skip cleanly with exit code zero. Test portable internal logic separately with fake inputs, including domain-unit and invariant cases.
      Done when: a generated repository runs its unit pass without integration tests, the credential-free integration pass reports skipped, and fake-data tests do not depend on paid services.

- [ ] 1.10a `Rinzler78.Templates` — DocFX: a `docfx.json`, the API documentation build,
      and the workflow publishing each site to GitHub Pages. The template holds only
      `docs.sh` and the tool manifest today.
      Done when: a regenerated repository with an assembly builds its site, and a
      member without documentation fails with `CS1591`

- [ ] 1.10c `Rinzler78.Templates` — credential-shaped strings: a pre-commit hook and a
      CI check that fail on one, and a packaging check that fails on a credential-shaped
      constant in a package.
      Done when: a seeded key in a sample configuration fails the hook, the CI check and
      the packaging check, each naming the file and line

- [ ] 1.10d `Rinzler78.Templates` — test-first status check. Every real commit is green; prove the test fails against the relevant pre-implementation state using a counterfactual CI run, never a deliberately failing committed snapshot. A fix includes a regression test.
      Done when: a seeded regression fails without the fix and passes with it, and CI refuses a fix without an eligible regression test.

- [ ] 1.10f `Rinzler78.Templates` and the Toolkit — the harness `agent-harness`
      requires and 1.3 claimed: `WORKFLOW.md`, the `PreToolUse`, `PostToolUse` and
      `Stop` hooks, the guard refusing edits while `develop` or `master` is checked
      out, a credential detector before a write, and the agent and command directories.
      The commit hook also refuses a retired branch (after every required merge), and the detector is the one of 1.10c,
      reused.
      Done when: each hook refuses its seeded case, and the Toolkit regenerates all of
      it byte-identically

- [ ] 1.10g `Rinzler78.Templates` — validate small OpenSpec capability changes in CI and seed a lightweight `openspec/` tree with durable scenarios and ADR links. GitHub Issues/Projects hold task state; do not generate a competing backlog. Configure `to-spec` and refresh vendored skills through a reviewable PR.
      Done when: a scratch repository refuses an invalid specification and the refresh creates a reviewable change.

- [ ] 1.10h `Rinzler78.Templates` — `renovate.json`, so freshness measures real bump PRs by author `renovate[bot]`. Install the application on the organisation and intended repositories through M.2/1.12.
      Done when: a generated configuration validates and the freshness hook flags a seeded stale bump PR by author.

- [ ] 1.10i `Rinzler78.Templates` — enable the unjustified-suppression rule of 1.8e in
      the templates, as `coding-principles` requires; the mechanism lives in
      `Rinzler78.Build`, so it behaves the same under F5 and in CI.
      Done when: a seeded bare suppression fails, and a justified one builds

- [ ] 1.10j `Rinzler78.Templates` — the `pull_request_target` ban check in the CI,
      exempting `promotion.yml`.
      Done when: a seeded workflow using the trigger fails the check

- [ ] 1.10k `Rinzler78.Templates` — the `RinzlerLayer` template parameter, which
      `Here.Sdk.Build` validates against its vocabulary.
      Done when: a regenerated project carries the layer it was given

- [ ] 1.10p `Rinzler78.Templates` and `Meta` — conform the repository-local
      Bash tooling facade in Toolkit, generated repositories and Meta to the
      uniform verb contract. Each script exports callable functions and guards
      its standalone entry point; internal calls source scripts and invoke
      functions in the same shell, with no cascading or recursive processes.
      Local use and CI call the same entry points.
      Done when: each generated template and Meta expose the required verbs;
      direct execution preserves arguments and exit status; source-only invocation
      has no operational side effect; a composite restore/build/package canary
      executes each dependency once in the same shell and propagates a seeded
      failure. Verify applicable commands on supported hosts.

- [ ] 1.10l `Rinzler78.Templates` — implement idempotent `setup-env` provisioning
      from pinned manifests for the selected repository and host/target profile:
      SDKs, workloads, tools, Android/JDK, Xcode, required platform components and
      simulator runtimes. Automatically acquire, install and initialize the
      pinned Xcode (27.2 or workload-compatible successor for .NET 11 Apple,
      15.4 for the frozen runner) on compatible authorized hosts and select via
      `DEVELOPER_DIR`. Diagnose external host, authentication, licence or
      privilege prerequisites and keep `--check` non-mutating.
      Done when: a generated repository on a compatible incomplete host installs
      missing components, its build/run/test canaries pass, a repeat invocation is
      idempotent, and a missing component or unsupported host is accurately
      reported by the non-mutating check. Exercise both Apple profiles on their
      appropriate hosts and the applicable Windows/Android/portable profiles.

- [ ] 1.10n `Rinzler78.Templates` — harness CI support for macOS and Windows jobs: the
      fork-exclusion condition, and the disjoint matrix routing the Xamarin heads to the
      self-hosted runner and the modern iOS heads to the hosted image. `ci.yml` is
      ubuntu-only today and is a byte-identical harness file, so this is a template
      change.
      Done when: a scratch workflow routes each head to its runner and a fork pull
      request never reaches the self-hosted one

- [ ] 1.11 The domain reviewers `release-flow` requires, `spec-reviewer` and
      `package-api-reviewer`: written, joined to the required checks in
      `scripts/_provision-forge.sh`, and carried by the template.
      Done when: each fails a seeded violation in a scratch repository and passes the
      conforming one, and the script requires them alongside `verify` and `lint`

- [ ] 1.10b `Rinzler78.Templates` — the three issue forms (bug, feature, chore; the
      template ships two), asking for the target framework and the linked proposal, and
      the label file: the fourteen `release-flow` enumerates — five triage states, the
      seven types `feat`, `fix`, `perf`, `docs`, `chore`, `refactor` and `test`,
      `breaking-change` and `blocked`. The template's `bug` and `feature` are renamed,
      and its extras `dependencies` and `security` are removed.
      Done when: the label file holds exactly those fourteen, and each form applies one
      of them

- [ ] 1.10m `Rinzler78.Templates` — the triage workflows: `ready-for-agent` refused
      without exactly one type, `breaking-change` requiring `!` and a migration section,
      and a `feat` issue with no linked OpenSpec change losing `ready-for-agent`.
      Done when: each refusal is demonstrated on a scratch pull request

- [ ] 1.11a `scripts/_provision-forge.sh` — the `copilot_code_review` rule, and an
      idempotent verification mode that reads every setting back and reports drift
      without changing anything. The script carries neither today.
      The script reads the repository's visibility and reports the rulesets, the
      `release` environment and Pages not applicable on a private one; today it calls
      them unconditionally and fails there. The labels of 1.10b are created from the label file, and GitHub Pages is enabled
      with Actions as its source; the verification mode reads both back.
      Done when: on a public scratch repository the verification mode reports conforming
      after an apply, on a private one it reports those items not applicable, and reports a seeded drift; the Toolkit is applied only by 1.11f

- [ ] 1.11b `Rinzler78.Templates` and `scripts/_provision-forge.sh` — `promotion.yml`,
      run from `master`'s own copy through `pull_request_target`, refusing any source
      but the repository's `develop` and its `hotfix/` branches, and the
      `promotion-source` check required on `master` and read back by the verification mode of 1.11a. Neither exists today.
      Done when: a pull request from `develop` or a `hotfix/` branch is accepted and one
      from any other branch is refused, on a scratch repository

- [ ] 1.11d Remove publisher-side `repository_dispatch` from the release design. A published version is discovered by the central periodic NuGet reconciler (1.22); the producer publishes through its own NuGet OIDC policy, records signed release evidence and exposes the public surface diff for later diagnostic enrichment.
      Done when: the producer workflow carries no cross-repository dispatch or shared registry secret, and the central reconciliation discovers a scratch published release.

- [ ] 1.11e `Rinzler78.Templates` — `lockfile-sync` serves both Renovate and the reconciler's actor. The consumer owns restore with `--force-evaluate` and commit of its lockfile; Meta edits dependency manifests only. A `global.json` SDK pin requires no lockfile update. Use an identity whose push starts required checks.
      Done when: both kinds of scratch bump PR converge to a regenerated lockfile and green required checks.

- [ ] 1.11f Publish the minimum conforming template version required by the first native binding (see the minimum harness milestone below). Install Renovate, verify the organisation ruleset/check and OIDC pilot, promote through `master`, and tag only after 1.22 can discover it. The minimum binding template need not await UI and unrelated cockpit features. Subsequent template capabilities publish independently before their first affected repository.
      Done when: the Toolkit's required checks and forge settings verify, the tag publishes and Meta discovers the versions; a generated binding passes the relevant gates. 1.8g–1.8j remain separate acceptance issues for their applicable libraries/hosts.

- [ ] 1.12 Implement Toolkit repository provisioning under the organisation. Generate from the latest template, record its version, configure signing, `develop` and `master`, forge checks applicable to current visibility, install Renovate and grant central reconciliation access. Before the first conforming alpha, verify conformity, make the repository public and configure a per-repository release environment and scoped nuget.org OIDC trusted-publishing policy (portal steps owned by the maintainer). Store only required private integration HERE credentials, requested before use, as repository secrets; public demos never receive them. Wire `Here.Sdk.Build` after 1.14 into all applicable `Here.Sdk.*` repositories except itself. Add the repository to Meta under `repos/<name>` tracking `develop`; configure the appropriate runner by platform.
      Done when: end-to-end provisioning of `Here.Sdk.Build` and a private preparation scratch repository converge idempotently; the latter's transition to a public release-ready state verifies.

- [ ] 1.13 `Here.Sdk.Build` — the domain specialisation: the layer vocabulary of the
      eight-layer map, the forbidden dependencies of the inward layers, the required
      analysers, and the HERE non-affiliation fragment, required in `<Description>` and in each package
      `README.md`, all declared through the
      generic mechanisms of `Rinzler78.Build` as extended by 1.8e, declaring the layers that own their surface and enabling the
      domain-semantic value-object check (permitting technical primitives) and the architecture check, with the rule that a wrapper holds exactly
      one ecosystem package reference and no `ProjectReference` crosses a repository
      boundary.
      Done when: a scratch consumer violating the vocabulary, a forbidden dependency,
      the fragment, a domain quantity expressed without its required value object or the layer rules cannot build, and a conforming one including a technical double does; a props/targets package
      never imports itself, hence the scratch consumer

- [ ] 1.14 Publish `Here.Sdk.Build` by signed tag, following
      `docs/runbooks/nuget-publication.md`.
      Done when: the package is restorable from nuget.org at the tagged version

## Native columns — start after minimum binding harness

Begin the first binding as soon as its minimum conforming harness, Build and specific runner and credentials exist. Prepare the other binding independently. The native samples need the visitor-credential checks and their applicable real-platform evidence before shipping. P.1/P.2 acquisition and bridge decisions and the relevant P.4 canary precede binding design. The full cockpit, facade, UI matrix, shared hosting and later acceptance cannot delay unrelated binding implementation.
- [ ] 2.1 Self-hosted macOS runner: pin Xcode 15.4 and the final Xamarin.iOS release compatible with Xcode 15 (record the exact version from P.4), ephemeral dedicated account, no personal keychain access, fork exclusion and `pull_request_target` ban before Xamarin builds.
      Done when: verification reports pinned Xcode/Xamarin.iOS versions, rejects drift and runs a canary on the actual runner.

- [ ] 2.2 Decision: the runner of Xamarin.Android 13.2.2, compile API 33 and target API 34 only if proven supported in P.4. Choose self-hosted or supported hosted Windows runner, with the dated support horizon.
      Done when: an ADR records the identity, pinned toolchain and effective target API measured by a canary.

- [ ] 2.3 The Windows runner of the Xamarin.Android chain, per 2.2, with the same
      verification and isolation rules as 2.1; a no-op when 2.2 keeps the hosted image.
      Done when: a canary job builds on it, or 2.2 records that none is needed

- [ ] 2.4 Provision only authorized private HERE Explore credentials needed by integration tests and acquisition spikes, with usage limited to the free quota. Record names and rotation metadata for 1.27 without storing values in source or public artifacts. Visitors provide their own native/JavaScript demo credentials; upper-layer public examples use fake data and shared Server demos never expose owner credentials.
      Done when: private tests are provisioned with the required scoped credentials, quota limits and redaction, and a public artifact/endpoint scan finds no owner key.

- [ ] 2.5 `Bindings.iOS` — separately pin the modern and final-Xamarin-compatible Explore SDK `.xcframework` versions through P.1/P.2/P.4. Commit version-specific public API baselines using the proven Swift bridge and authorized native acquisition. Target no native SDK binary in NuGet, subject to P.1 proof for direct and indirect consumers.
      Done when: both target generations have reviewable published upstream baselines and native consumer canaries.

- [ ] 2.6 `Bindings.iOS` — project the entire publicly bindable Explore API of each pinned native SDK version. Reflect over the bound assembly against its corresponding baseline, record justified exclusions and validate native lifecycle/interop. Integration tests use authorized private credentials.
      Done when: exhaustive Explore coverage for each supported version is verified before stable publication and gaps have explicit justified decisions.

- [ ] 2.7 `Bindings.iOS` — modern iOS sample at .NET 11 if P.4 passes, otherwise .NET 10, directly consuming the binding without added architectural pattern. Route calculation, display and instructions with a visitor's own credentials; no Navigate edition or real guidance.

- [ ] 2.8 `Bindings.Android` — separately pin modern and Xamarin-compatible Explore AAR versions through P.1/P.4; resolve from official authenticated Maven and commit each generator `api.xml` baseline. Target no native SDK binary in NuGet, subject to P.1 proof for direct and indirect consumers.

- [ ] 2.9 `Bindings.Android` — project the entire publicly bindable Explore API for each pinned SDK version, with version-specific coverage baseline, justified exclusions, native lifecycle and integration tests using authorized private credentials.
      Done when: exhaustive Explore coverage for each supported version is verified before stable publication.

- [ ] 2.10 `Bindings.Android` — modern Android sample at .NET 11 if P.4 passes, otherwise .NET 10, directly consuming the binding. Visitor-provided credentials, route calculation, display and instructions; no Navigate edition or real guidance.

- [ ] 1.10e `Rinzler78.Templates` — visitor credential entry and application-runtime configuration for public mobile and native samples; cache only visitor-provided credentials where the platform supports secure storage. For authorized private integration use, configuration is untracked and runtime injected. Fail CI on seeded literals in manifests/artifacts and tracked credential files.
      Done when: a visitor can supply and clear their own credential without rebuilding, a fake-data demonstration runs credential-free where applicable, and owner credentials never appear in a public artifact.

- [ ] 2.11 `iOS` — idiomatic C# wrapper referencing its binding only; own interface where justified, explicit native lifecycle, cancellation and ownership. Register service providers only through DI (singleton permitted when justified), not native views or UI controls. Unit-test portable logic internally.

- [ ] 2.12 `iOS` — final Xamarin.iOS sample in MVC Cocoa and modern iOS sample at the .NET version proven by P.4, in MVVM-C. Each uses its visitor's own credentials and demonstrates calculation, display and instructions, with a justified architecture ADR.

- [ ] 2.13 `Android` — idiomatic C# wrapper referencing its binding only; own interface where justified, explicit native lifecycle, cancellation and ownership. Register service providers only through DI (singleton permitted when justified), not native views or UI controls. Unit-test portable logic internally.

- [ ] 2.14 `Android` — Xamarin.Android 13.2.2 sample in MVP and modern Android sample at the .NET version proven by P.4 in MVVM/UDF. Visitor credentials; calculate, display and present instructions. Record the architecture ADR and justify its choices.

## Parallel harness acceptance and cockpit work

Start these workstreams as their prerequisites are available; finish each applicable acceptance before the affected repository publishes. Full cascade, gallery, board, detection and audit work proceeds alongside native implementation and is required before stable ecosystem publication.
- [ ] 1.8g Mutation gate acceptance and correction of the historical 1.8 implementation. The changed-code mutation floor is fixed at 70 %, the target is 85 %, and a full-suite score is compared only with prior full runs of the same project. Never use a global score as the differential floor.
      Done when: a generated library demonstrates the fixed floor and a non-regressing global comparison, including the first actual GitHub workflow run and badge rendering.

- [ ] 1.8h Coverage gate acceptance from 1.8b in an actual generated repository CI run. Generated and behaviorless code exclusions must use deterministic, documented rules; ordinary handwritten behavior remains measured.
      Done when: reproducible reports pass/fail for the floor, changed lines and branches, and each eligible exclusion is evidenced instead of inferred from low coverage.

- [ ] 1.8i Trimming acceptance from 1.8c against the published Build and a real generated `Committed` library promotion.
      Done when: full AOT runs, the measured sizes are posted and a seeded size regression fails the promotion check.

- [ ] 1.8j Optimisation acceptance from 1.8d with the published Build on supported platform toolchains in P.4. Run only optimisations actually supported by the target, with evidence of R8/AOT/LLVM/WASM or alternatives when applicable.
      Done when: real Debug and Release application builds prove the intended supported properties, differential feature checks omit costly promotion work, and full promotion applies supported optimisations. Evidence distinguishes supported, unavailable and pending hosts.

- [ ] 1.15 Request the `Rinzler78.` prefix reservation. This does not wait on anything
      else: `Rinzler78.CometBFT.Client` is already published under the same owner, so
      the prerequisite is met. The outcome is decided by nuget.org and never blocks a
      task; the search index reports the prefix as unverified while no reservation
      exists.
      Done when: the request is filed and its date recorded in the runbook

- [ ] 1.16 Conform Meta to the generated harness without replacing its history: install minimum CI and OpenSpec checks, Git Flow promotion workflow on `master` before requiring it, and differential/full grids appropriate to Meta. Install the central reconciliation identity and Renovate.
      Done when: feature PR checks and the promotion-source check run green, and the template version is recorded.

- [ ] 1.17 `Meta` — forge settings applied by `_provision-forge.sh`, once 1.16 gives
      the rulesets the checks they require.
      Done when: the script's verification mode reports every setting of 1.5 plus the
      Copilot review rule, `promotion-source`, GitHub Pages and the domain reviewers,
      with nothing to change

- [ ] 1.18 `Meta` — founding ADRs: poly-repository rationale, public visibility,
      templates generated not synchronised, frozen Xamarin toolchain, deferred Linux
      desktop, self-hosted runner isolation, deliberate absence of `CODEOWNERS`.
      Reuse the accepted ADR-M-0001 through ADR-M-0006 where they cover these decisions.
      Done when: each exists under `docs/architecture/decision-records/` as
      `ADR-M-NNNN-*.md`, with context, decision and the alternatives rejected; the frozen-toolchain one carries its dated market survey
      and a written exit condition

- [ ] 1.19 Confirm Meta's public visibility, linked specification and preparation-to-public-alpha policy.
      Done when: the history secret scan is clean and the public-visibility ADR exists.

- [ ] 1.21 `Meta` — NUKE orchestrator skeleton, with its unit tests where it holds
      logic.
      It also hosts the catalogue script of 1.20.
      Done when: its target list runs locally and in CI, its unit tests pass, and the
      catalogue validation runs through it

- [ ] 1.22a Complete the central reconciliation cascade: open bump PRs for the next topological consumer wave, edit `Directory.Packages.props` or SDK `global.json`, and leave lockfile regeneration to 1.11e in the consumer. Derive per-package/version/consumer status from registry/issue/pull request evidence; serialize or deduplicate conflicting writes, recover missed events, retry partial failures and block only transitive dependents of a failed/unpublished node. Independent branches continue.
      Done when: the first real edge from `Rinzler78.Build` to `Here.Sdk.Build` has a green bump PR; fixtures prove duplicate, concurrent, delayed, partially published and failed waves converge without duplicate PRs.

- [ ] 1.23 Enrich cascade bump PRs with the publishing package's surface diff from release evidence.
      Done when: a scratch public-API publisher's discovered release produces a bump PR containing the diff.

- [ ] 1.24 `Meta` — nightly integration job: refresh every submodule with
      `git submodule update --remote`, then build the graph from sources with each
      repository against the others' `develop`. A repository not yet created is
      reported as absent, never as a failure.
      It builds from a temporary run-specific local package feed of source-built dependencies, without cross-repository ProjectReference changes. Full AOT runs where the platform supports it. A failure opens an issue and never blocks a pull request.
      Done when: the job runs green on the repositories that exist and its report
      lists the absent ones, and a seeded break opens the issue

- [ ] 1.25 Publish a read-only aggregate view of GitHub Issues/Projects progress across repositories, linking canonical issues rather than deriving task status from OpenSpec checkboxes.
      Done when: the view renders issue/project status for the existing repositories on GitHub Pages.

- [ ] 1.26 `Meta` — gallery page, ordered by layer, each application with its
      one-sentence delta.
      Done when: a fixture catalogue renders in layer order, an empty one renders
      without failure, and the page is published to GitHub Pages

- [ ] 1.27 `Meta` — scheduled-issue reminders: a ninety-day rotation reminder for each
      HERE secret, and an expiry reminder sixty days ahead for each signing
      certificate, and for the cascade identity of 1.11c at the end of the lifetime its ADR names. The
      jobs read a committed metadata file of names and expiry dates,
      never a secret value; 9.1 writes the certificates' entries.
      Done when: a fixture of two secrets and one certificate opens the expected
      issues in `Meta`

- [ ] 1.28 `Meta` — HERE SDK release detection: read `heremaps/here-sdk-examples`
      releases through the GitHub API against a committed cursor, open a
      `needs-triage` / `chore` issue in the affected binding repository, and link —
      never parse — the documentation release notes.
      Done when: a recorded release fixture produces the expected issue in a dry run;
      real issues start with the binding repositories of phase 2

- [ ] 1.29 `Meta` — separate detection for the JavaScript column, which versions
      independently on `js.api.here.com`, is absent from the examples repository and
      returns 404 on the npm registry.
      Done when: a recorded page fixture produces the expected issue in a dry run

- [ ] 1.30 Meta ecosystem audit, first half: scoped catalogue containment (`Rinzler78.Here.Sdk.*` plus the two Toolkit identifiers), issue evidence and forge verification through 1.11a. Ignore unrelated `Rinzler78.*` packages. An absent repository is reported as absent during realisation.
      Done when: each check has passing and failing fixtures, including an out-of-scope package, and the nonblocking nightly audit is green on existing repositories.

- [ ] 1.30a `Meta` — the **ecosystem audit**, second half: demonstration coverage, ADR
      integrity and dead deny rules, harness drift, and version literals in
      specifications — a requirement naming a concrete version that is not one of the
      two declared freezes is reported, dated store facts, target framework generations and
      rationale quoted in `design.md`, and the version a requirement quotes as the reason
      for a choice, being the exempt class, written in the audit's
      configuration; the layer assignment of each applicable package; that no repository holds a
      registry key; and the deliberate absence of `CODEOWNERS`.
      Done when: each check has a failing and a passing fixture

## Contract extraction and standardisation

Requires native wrappers and the capability spike; publish prerequisite packages in topological order.
- [ ] 3.1 Throwaway spike on the HERE Maps API for JavaScript. The code is discarded and
      committed nowhere; the capability matrix is the deliverable, and extraction
      cannot start without it.
      The spike runs on a personal key that is never committed.
      Done when: the matrix is recorded as an ADR in `Meta` (`ADR-M`)

- [ ] 3.2 `Common` — extract value objects for actual domain units, immutable values and construction-time invariants, with conversions explicit at boundaries; portable logic unit tests cover valid and invalid values, boundary and unit behavior.

- [ ] 3.3 `Common` — sample: Blazor WASM page, no HERE key required

- [ ] 3.4 `Abstractions` — extract capability-specific service, rendering and testing contracts from native wrappers and 3.1; `Common` is in layer 3. Initial packages are `Abstractions`, `.Rendering` and `.Testing`; `.Offline` is cancelled and `.Navigation` is deferred until positive P.3. Contract interfaces require a concrete substitution or boundary rationale; expose optional native capabilities through specialized DI-resolvable interfaces and typed outcomes for expected service failures. Rendering exposes functional map operations (display route, map state and interactions), with native UI controls managed by platform adapters outside DI. REST implements service contracts; fake providers cover supported operations.
      Done when: initial capability boundaries, typed failure outcomes, optional capability composition and dependency directions are verified, the shared conformance fixtures prove the common contracts, and the three initial packages are restorable.

- [ ] 3.4a **Cancelled / superseded** — unstarted `Abstractions.Offline` work, formerly included in 3.4, is removed with offline maps and HERE Positioning. Retain this migration record without a completion claim.

- [ ] 3.5 `Abstractions` — sample: Blazor WASM driven by the in-memory provider,
      demonstrably running with no HERE credential

- [ ] 3.6 **Cancelled / superseded** — the original unstarted `Core` extraction is removed. Keep this ID as migration evidence; no separate repository/package for generic credentials, cache, logging and resilience. Use the existing owning layer for justified logic.

- [ ] 3.7 **Cancelled / superseded** — the original unstarted `Core` Blazor Server demonstration is removed with 3.6. Retain the ID as migration evidence; no demo endpoint is allocated.

- [ ] 3.8 `iOS` and `Android` — verify the native wrappers against the extracted
      contracts: a public change of a wrapper needs an ADR.
      Done when: the wrappers' tests and samples still pass against the extracted
      contracts, and every public change carries an ADR

- [ ] 4.1 `Here.Sdk.Standard.Adapters` — `Standard.Android` and `Standard.iOS` adapters to the contracts, separate from the façade repository.
      Done when: each adapter wraps its wrapper without changing its public surface; the wrapper tests and samples still pass.

- [ ] 4.2 Samples: `Standard.iOS` at the modern .NET version proven by P.4 and `Standard.Android` at frozen Xamarin.Android 13.2.2, sharing one linked business-logic file; CI proves identical path and no copied file under `samples/`. Visitor credentials, route calculation, display and instructions.

## Portable services and presentation

- [ ] 5.1 `Rest` — Explore/free-quota-compatible geocoding/search, route calculation, instructions, traffic and raster tile services, exposing only supported non-rendering capabilities. Use justified interfaces, provider-only DI registration and internal unit tests for portable logic/domains. Authorized private integration tests are capped; public demo inputs are fake.

- [ ] 5.2 `Rest` — shared Blazor Server demonstration using fake route/service data without owner keys, exposing route calculation results and instructions according to the supported contract.

- [ ] 5.3 **Deferred until positive P.3** — add `Abstractions.Navigation` and the C# `Navigation` engine, progressing on the polyline, maneuver advance, deviation with hysteresis and permitted rerouting using simulated GPS. No paid SDK, Navigate edition, real-time production navigation, HERE Positioning or offline features. Use route instructions supported by Explore and stay within the confirmed free quota.
      Done when: the approved contract and engine are restorable and simulated guidance respects the evidenced permission/limits.

- [ ] 5.4 **Deferred until positive P.3 and 5.3** — recorded simulated GPS traces replayed as pure unit tests, with authorized integration tests only where permitted and within quota. Verify domain units, transitions and invariants.

- [ ] 5.5 **Deferred until positive P.3 and 5.3** — `Navigation` shared Blazor Server demonstration replays fake/simulated trace guidance and uses no owner credentials.

- [ ] 5.6 `Here.Sdk.Standard` — façade repository, distinct from `Here.Sdk.Standard.Adapters`. Conditional dependencies select native adapters or the portable fallback via service-provider-only `AddHereSdk()`. REST is required, Navigation is optional and deferred until positive P.3. Document that `Standard.Js` is outside the façade and portable fallback has no renderer.
      Done when: native and portable consumers independently resolve supported service and rendering capabilities, unsupported optional interfaces are absent, and no guidance dependency exists in the initial scope.

- [ ] 5.6a `Standard` — optional map-specific synchronization component for multiple independently managed providers. Synchronize mutually supported state bidirectionally; support disabling, reactivation from last user interaction, loop prevention and subscription detachment. Use deterministic contract fixtures and provider-specific tests.
      Done when: both directions, independent operation, reactivation, state transfer and disposal are proven with multiple fake providers; real mobile rendering is exercised in 7.3.

- [ ] 5.7 `Presentation` — neutral engine, immutable serialisable state, cancellable intents, portable internal logic tests, fake-data behavior and domain invariants. Interfaces have a documented substitution rationale.

- [ ] 5.8 `Presentation` — sample: Blazor WASM showing the engine state bare

- [ ] 5.9 `Presentation.Mvp`, `.Mvvm` — the two pattern adapters, the MVVM one
      carrying the diff and the key-stable collections

- [ ] 5.10 `Presentation.Android`, `.iOS` — UI-thread marshalling, lifecycle and rotation survival. Platform-native UI controls live in platform adapter code; functional rendering contract stays separate and DI registration concerns service providers only.

## JavaScript column and web hosting

Static Pages deployment precedes the first public JavaScript sample. Shared server hosting precedes the two initial live Server demonstrations; Navigation is conditional after P.3. Deployment is separate from package construction.
- [ ] 1.10o `Rinzler78.Templates` — static demonstration publication to GitHub Pages with fake data or visitor-provided credentials; prevent maintainer/server-side credentials in public artifacts.
      Done when: seeded owner/server-side keys fail the artifact check and the public demonstration runs without them.

- [ ] 6.1 Replace the planned maintainer-owned public JavaScript key with visitor-supplied credentials where a live HERE JavaScript feature is demonstrated; upper-layer public examples use fake data. Validate the visitor input flow and quota/authorization boundaries before the first live JavaScript public sample.
      Done when: no owner key is injected into Pages or exposed by Server, and a visitor can run the relevant sample with their own authorized credentials.

- [ ] 6.2 `Bindings.Js` — pin HERE Maps API for JavaScript, C# interop and version-specific coverage of the documented supported Explore/free-quota surface, with justified exclusions and private integration tests.

- [ ] 6.3 `Bindings.Js` — sample: Blazor WASM, raw `H.Map`, no pattern

- [ ] 6.4 `Js` — idiomatic C# wrapper, referencing its binding only; own interfaces where justified, native browser lifecycle and cancellation. Provider-only DI registration, portable internal logic tests.

- [ ] 6.5 `Js` — sample: Blazor WASM

- [ ] 6.6 `Standard.Js` — JavaScript adapter to the capability contracts in `Here.Sdk.Standard.Adapters`, preserving the separate façade repository and its dependency direction.

- [ ] 6.7 `Standard.Js` — sample: Blazor WASM driven by the contract

- [ ] 6.8 `Blazor` — Razor UI components, Blazor adapter of the presentation engine and functional rendering operations; map controls remain UI components, not DI services. Public demonstrations use fake data unless the visitor explicitly supplies their credentials.

- [ ] 6.9 `Blazor` — samples: WASM, Server, WPF host, WinForms host, with FlaUI
      launch smoke tests on the two desktop hosts

- [ ] 6.9a Choose and provision shared hosting for the two initial Blazor Server demonstrations (`Rest`, `Blazor`) and reserve an optional third route for `Navigation` only after positive P.3. Public endpoints use fake data or visitor-scoped authorization without exposing owner credentials. Keep static WASM/documentation on Pages.
      Done when: the two initial endpoints deploy with distinct runtime configuration and no owner credential exposure; the conditional route is activated only after guidance approval.

## Cross-platform heads

- [ ] 7.1 `Forms` — Xamarin.Forms 5.0.0.2612 renderers, frozen Android and iOS heads with the compatible Explore artifacts; MVVM, one sample per head, native view lifecycle and visitor credentials where applicable.

- [ ] 7.2 `Maui` — MAUI handlers, four heads at the modern .NET version proven by P.4, `BlazorWebView` handler on Windows and Mac Catalyst. One sample per head, platform-managed controls and capability-scoped route display/instructions.

- [ ] 7.3 Façade sample — MAUI four heads at the modern .NET version proven by P.4, `.csproj` with no platform condition, plus native/JavaScript provider selector, transferable state preservation and simultaneous maps on Android/iOS with toggleable synchronization (5.6a). Prove independent service/rendering composition and capability discovery; render the route and instructions only initially. No owner credentials.

## Verification harness

- [ ] 8.1 `Meta` — compatibility projects covering .NET 10 and .NET 11 library target frameworks and applicable frozen targets, with conditional modern application target results from P.4. Block on applicable regressions, report unavailable targets explicitly.
      Done when: each supported framework's seeded API regression fails.

- [ ] 8.2 Emulator and simulator substrate for the matrix entries that need one; the
      Mac Catalyst and Windows heads run natively on their runner. The matrix routes
      by generation: the Xamarin heads to the self-hosted runner pinned at Xcode 15.4
      on macOS 14, the modern iOS heads to a GitHub-hosted macOS image carrying the
      Xcode the current `dotnet/macios` release requires. It precedes 8.3, which
      cannot run without it.
      Done when: a canary application starts on each substrate

- [ ] 8.3 One parameterised user interface suite, housed in `Meta` and driving each
      application's CI-built artefact, never a `ProjectReference` — a single `net10.0`
      xUnit
      project holding the initial route calculation/display/instructions scenario once behind a driver abstraction, with capability-specific assertions and fake data or authorized visitor test configuration, with
      an Appium adapter for the Apple and Android heads and a FlaUI adapter for the
      Windows heads — executed once per head by a matrix, Xamarin included, the Xamarin entries disjoint from
      the others so an unavailable runner blocks nothing else.
      Done when: a seeded divergence of one head from the canonical scenario fails that head's entry and no other, and the suite is wired into the workflow of
      the pull request into `master` of each repository that owns a head, a required
      check once that repository is public (10.1)

- [ ] 8.4 `bUnit` on the Razor components, in `Blazor`; Playwright on the browser
      journeys, in `Meta`.
      Done when: a seeded regression fails each, and both are wired into the workflow of the pull request into `master` of their
      repository, required checks once it is public (10.1)

- [ ] 8.5 `Rinzler78.Templates` — upgrade merge check, a required check of the binding
      repositories, which keep the decision; `Meta` hosts the canonical scenario it
      runs, and the template version is published and regenerated into each binding
      repository by pull request: a proposal raising a pinned HERE artefact does not
      merge on an empty surface diff alone — the integration suite and the canonical
      scenario have both run and are green.
      Done when: a proposal raising a pin with an empty diff does not merge until both are green

## Signing

- [ ] 9.1 Android keystore and Apple certificate, private key and provisioning
      profiles into GitHub Actions secrets; temporary keychain created and destroyed
      per job, nothing written to the workspace.
      The Apple developer account and the Google Play account are prerequisites only you
      can supply.
      Each certificate's expiry date is recorded in the metadata file read by 1.27.
      Done when: a canary job signs a dummy artefact and leaves no file in the workspace

- [ ] 9.2 Verify the dedicated runner account of 2.1 holds no signing material in its
      login keychain

## Stable publication and closure

- [ ] 10.1 Verify that each extraction repository was made public before its first conforming alpha and its forge settings, Pages where applicable and scoped per-repository NuGet OIDC policy remain conforming.
      Done when: every intended public repository is verified and the remaining audit findings are resolved.

- [ ] 10.2 Publish stable in topological order, one repository at a time, driven by
      the release cascade of 1.22 and 1.22a, and verify a full propagation. A
      repository leaving 0.x first carries its stability ADR.
      Done when: every package in the initial approved scope is restorable at its stable
      version, and the audit reports that scope complete. The two guidance packages
      can publish only if approved by P.3 and after their separate acceptance.

- [ ] 10.3 Store submissions for the .NET and MAUI heads; **release artifacts only
      for both Xamarin heads**, each `README.md` naming its dated cause.
      The .NET and MAUI heads go through TestFlight and Play internal testing; the
      Xamarin heads ship signed ad-hoc artefacts, and a check fails any workflow with a
      Xamarin store upload step.
      Each application also gets a GitHub Release artefact workflow. The store consoles
      are steps only you can take.
      Done when: each submission is filed and each artefact is attached to a release;
      a store's verdict is recorded when it arrives and never blocks this task

- [ ] 10.4 Publish the gallery with links to each approved capability demonstration and each DocFX site. Host `Rest` and `Blazor` Server on shared infrastructure initially; Navigation only after positive P.3. Static web demos are on GitHub Pages; native/desktop links target release artifacts and store channels as applicable. Public demos expose no owner credentials.
      Done when: the 29 initial demonstrations resolve through their appropriate channels and shared Server endpoints answer using fake or visitor-authorized data; the conditional thirtieth demo is published only with guidance approval.

- [ ] 10.5 Promote completed small OpenSpec capability deltas into `openspec/specs/` and archive their change proposals. Verify linked GitHub issues/project states and evidence, without retaining a duplicate mutable checklist.
