# secrets

## ADDED Requirements

### Requirement: HERE credentials never enter the repository and never block a contributor

HERE credentials SHALL reach a **build or a test run** through GitHub Actions
secrets in CI — `HERE_ACCESS_KEY_ID`, `HERE_ACCESS_KEY_SECRET`, `HERE_API_KEY` — and
through user secrets or environment variables locally. They SHALL NOT appear in any
committed file, sample configuration, or test fixture.

This concerns how a credential reaches an **application or a test project**. How it
then reaches the **SDK** is a separate rule: the application binds it from its own
configuration and passes it explicitly at registration, and no package reads an
environment variable on its own initiative.

Integration tests SHALL **skip cleanly** when credentials are absent, reporting as
skipped rather than failed, so that a contributor or a fork can run the full suite
without any HERE account.

A pre-commit hook and a CI check SHALL detect credential-shaped strings and fail.
Secrets SHALL be rotated every ninety days, tracked by a scheduled issue in `Meta`.

#### Scenario: a fork runs the suite without credentials
- **GIVEN** a clone with no HERE credentials configured
- **WHEN** `./scripts/test.sh` runs
- **THEN** unit tests pass, integration tests report as skipped, and the exit code
  is zero

#### Scenario: a leaked key is caught before the commit
- **GIVEN** a developer pastes an access key into a sample configuration
- **WHEN** they attempt to commit
- **THEN** the pre-commit hook refuses the commit and names the file and line

### Requirement: No package ever carries a credential, and none has a default

No package SHALL embed a credential, and none SHALL provide a default value for one.
Credentials SHALL reach the SDK exclusively through the registration options —
`AddHereSdk(options => …)` — bound from the integrator's own configuration.

A missing credential SHALL fail **loudly at registration**, naming the option that
is absent and how to supply it, never silently at the first network call where the
symptom is a meaningless authentication error.

The packages SHALL NOT read an environment variable or a well-known file on their
own initiative: implicit credential discovery makes the source of a key invisible to
the integrator and unpredictable across environments.

#### Scenario: a missing key is named at startup
- **GIVEN** an application that registers the SDK without credentials
- **WHEN** the service provider is built
- **THEN** it throws, naming the missing option and the documentation anchor

#### Scenario: no package ships a usable default
- **GIVEN** any published package
- **WHEN** it is scanned for credential-shaped constants
- **THEN** none is found, and the packaging check fails the build if one appears

### Requirement: Public demonstrations use visitor-provided credentials

No public demonstration or released application SHALL contain or fall back to the
owner's HERE credentials. Upper-layer samples SHALL start with fake data by default;
real provider mode SHALL request the visitor's own credentials and explain the
required entitlement. Binding and wrapper samples that cannot work without a real
provider SHALL offer a clear credential-entry screen and avoid failing at launch.

A native application SHALL configure credentials programmatically, never hardcode
them in `AndroidManifest.xml` or `Info.plist`. If a user chooses to persist their own
credentials, the native application SHALL use platform secure storage. Locally,
contributors may supply their own credentials through untracked configuration or
environment variables as appropriate; no build SHALL embed these values in a
redistributed artifact. The README SHALL describe provisioning an eligible Explore
credential and the absence of the owner's credential in public distributions.

#### Scenario: a published native application starts without an owner credential
- **GIVEN** a visitor installs a released native demonstration
- **WHEN** they launch it without configuring HERE access
- **THEN** it shows fake mode or an explicit credential-entry screen
- **AND** no owner credential is present in the binary or used on the network

### Requirement: Signing material is a secret with its own lifecycle

Publishing through stores and signed artifacts requires material that is neither a
HERE credential nor a build setting, and which SHALL be treated with the same rigour:
the Android keystore and its passwords, and the Apple signing certificate, private
key and provisioning profiles.

This material SHALL live exclusively in GitHub Actions secrets, base64-encoded where
binary, and SHALL be materialised into a temporary keychain or keystore for the
duration of a job and destroyed at its end — never written into the workspace, never
committed, never printed.

Expiry SHALL be tracked: Apple certificates and profiles expire, and an expired
profile fails a release at the worst moment. A scheduled job in `Meta` SHALL open an
issue sixty days before any expiry it knows of.

The self-hosted runner SHALL NOT hold this material in the personal login keychain;
the dedicated account required by `toolchain` exists partly for that reason.

#### Scenario: signing material never touches the workspace
- **GIVEN** a release job that signs an artifact
- **WHEN** the job completes or fails
- **THEN** the temporary keychain is deleted and no key material remains on disk

#### Scenario: an approaching expiry is surfaced early
- **GIVEN** a provisioning profile expiring in fifty-nine days
- **WHEN** the scheduled check runs
- **THEN** it opens an issue in `Meta` naming the profile and its expiry date

### Requirement: Public web demonstrations isolate each visitor's credentials

Static WebAssembly demonstrations SHALL publish no owner key to GitHub Pages.
A visitor choosing real mode SHALL supply a HERE API key permitted for the site's
origin, and SHALL be informed that browser-side credentials are visible to their
own browser. Upper-layer fake mode SHALL require no account or credential.

`Rest` and `Blazor` Server SHALL run on the shared public server specified in
`demonstration`; `Navigation` joins only if the P.3 technical and entitlement spike
succeeds. The server SHALL use each visitor's credential exclusively for their own
session, prevent cross-session reuse and avoid logging, exposing or persisting
credentials. It SHALL NOT offer the owner's credential as a fallback. The README
SHALL explain these boundaries and how visitors provision suitable credentials.

A publication check SHALL fail if any owner credential occurs in a publicly
released artifact, including Pages payloads and server distributions.

#### Scenario: a visitor runs a static sample without credentials
- **GIVEN** a Pages demonstration with fake mode
- **WHEN** a visitor opens it without configuring a key
- **THEN** the fake journey works and no real HERE request is sent

#### Scenario: two visitors' real modes are isolated
- **GIVEN** two simultaneous server sessions with different visitor credentials
- **WHEN** they invoke the real provider
- **THEN** each request uses its own session's credential and neither is exposed in logs or browser responses

#### Scenario: a release contains an owner credential
- **GIVEN** a release artifact contains an owner credential
- **WHEN** the publication check inspects it
- **THEN** publication fails
