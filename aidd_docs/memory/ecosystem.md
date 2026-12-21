# Ecosystem

```mermaid
flowchart LR
  Human([Human])
  Agent([Agent])
  App([App])
  Vcs["GitHub · vcs.md"]
  Registry["nuget.org"]
  Here["HERE services"]
  Runner["Self-hosted Xamarin runner"]

  Agent -- cli --> Vcs
  Human -- web --> Registry
  Human -- web --> Here
  App -- http --> Here
  Vcs -- "tag v*" --> Registry
  Vcs -- "Xamarin jobs" --> Runner
```

## Services

- GitHub holds code, pull requests, rulesets and actions. Agents reach it with `gh`.
- nuget.org receives packages through trusted publishing over GitHub OIDC. No long-lived nuget.org key exists anywhere.
- Repositories become public before their first conforming prerelease. The approved target is a free GitHub organization, with a central Meta GitHub App using OIDC for periodic reconciliation. Migration and canary validation are pending.
- Publication procedure and its traps: `docs/runbooks/nuget-publication.md`.
- HERE services: applications use Explore and Base Plan APIs within included usage. Acquisition uses the documented authenticated Android Maven repository; iOS portal automation remains a spike.
- HERE credentials reach CI through GitHub Actions secrets and locally through user secrets or environment variables; the sets and their names are specified in `openspec/changes/001-ecosystem-foundation/specs/secrets/spec.md`.
- Never commit a credential. Packages hold none and read no environment variable. Integration tests skip when credentials are absent.
- Public demonstrations use synthetic data where possible and visitor-provided credentials for live requests. Rest and Blazor Server share hosting initially, with Navigation conditional; credentials sent to a server stay server-side.
- The self-hosted runner carries the frozen Xamarin column and nothing else, with a pinned Xcode. Modern iOS heads build on GitHub-hosted macOS images.
- A job verifies the runner's Xcode and fails if it moves. The Xamarin matrix is disjoint, so an unavailable runner never blocks other builds.
