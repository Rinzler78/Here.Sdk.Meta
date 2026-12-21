# openspec-methodology

## ADDED Requirements

### Requirement: The issue is the unit of work, the proposal is the specification

Work SHALL enter through a GitHub issue. Behavioural changes SHALL cite a durable capability requirement or an accepted OpenSpec delta. The
issue says *what is wanted and why now*; the change says *what the system will be
required to do*. Neither replaces the other.

An issue SHALL NOT reach `ready-for-agent` unless the behaviour it changes is
covered by a living capability requirement or an accepted change, or it is a
`chore` or `docs` item that alters no requirement.

#### Scenario: a behavioural issue without a proposal is held
- **GIVEN** an issue labelled `feat` that introduces behaviour without an existing requirement or linked OpenSpec change
- **WHEN** `ready-for-agent` is applied
- **THEN** the triage workflow removes the label and asks for the proposal

### Requirement: Every repository owns its OpenSpec tree

Each repository SHALL carry `openspec/specs/` for its living capability
specifications and `openspec/changes/` for proposals in flight. `Meta` SHALL hold
proposals whose scope is **ecosystem-wide only**; a change touching one repository
belongs to that repository.

#### Scenario: a single-repository change is not raised in Meta
- **GIVEN** a proposal affecting only `Here.Sdk.Rest`
- **WHEN** it is opened
- **THEN** it lives in that repository's `openspec/changes/`, not in `Meta`

### Requirement: A change records durable specification decisions

Each bounded behavioural change SHALL be a directory `openspec/changes/<nnn>-<slug>/` containing:

- `proposal.md` — why, what changes, and the impact, including whether it is destructive.
- `design.md` — the reasoning that settled each decision, and the alternatives
  rejected with their motive. Recording only the conclusion loses what a later
  reader needs most.
- `tasks.md` — links to GitHub issues covering the work and its dependencies, where useful.
- `specs/<capability>/spec.md` — the deltas, using `## ADDED`, `## MODIFIED` and
  `## REMOVED Requirements`.

Large initiatives SHALL be split into independently deliverable changes.
Routine implementation steps SHALL live in issues and reports of status in
GitHub Projects.

Every requirement SHALL use SHALL or MUST and SHALL carry at least one scenario in
`GIVEN / WHEN / THEN` form. A requirement without a scenario is an intention, not a
specification.

#### Scenario: an unscenarioed requirement is refused
- **GIVEN** a change containing a requirement with no scenario
- **WHEN** `openspec validate --changes --strict` runs in CI
- **THEN** it fails and the pull request is blocked

### Requirement: GitHub holds the authoritative work state

GitHub Issues SHALL represent individual work items, with explicit linked
dependencies and acceptance criteria. GitHub Projects SHALL aggregate and order
the work. Specification files SHALL hold durable behaviour and links to the
work items; a second manually maintained status ledger SHALL NOT be required.
The ecosystem audit SHALL report closed issues whose acceptance evidence is
missing and specification changes whose linked work is inconsistent with their
implementation.

#### Scenario: completed work is visible in the project
- **GIVEN** a work item linked to the pull request implementing its acceptance criteria
- **WHEN** the work is accepted and merged
- **THEN** its issue status and aggregate project reflect completion

### Requirement: Accepted deltas are promoted and archived

When all linked work for a change is accepted, its deltas SHALL be promoted into
`openspec/specs/<capability>/spec.md` and the change directory SHALL be moved to
`openspec/changes/archive/`. A change SHALL NOT remain open once its linked work is accepted and its capability requirements have been promoted.

#### Scenario: a finished change does not linger
- **GIVEN** a change whose linked issues are accepted and merged
- **WHEN** the ecosystem audit runs
- **THEN** it reports the change as awaiting promotion and archival

### Requirement: `to-spec` writes into the OpenSpec tree

The `to-spec` skill SHALL be configured, in every repository, to write into
`openspec/changes/<slug>/` in the format above. It SHALL NOT create a parallel
specification directory.

#### Scenario: a generated specification lands in the right place
- **GIVEN** an agent invoking `to-spec`
- **WHEN** the skill writes its output
- **THEN** the files appear under `openspec/changes/`, and `openspec validate` accepts them

### Requirement: Architecture decisions are recorded uniformly

An ADR SHALL be recorded whenever a decision constrains future work and its reason
would otherwise be lost — a presentation pattern, a trimming contract value, a
coverage contract value, a deviation from a platform's official guidance, a frozen
toolchain, a rejected alternative.

Conventions, identical in every repository:

- Path `docs/architecture/decision-records/ADR-NNNN-<kebab-slug>.md`, numbered from
  `0001` within the repository. Ecosystem-wide ADRs, held by `Meta`, use the `ADR-M`
  prefix.
- Sections: **Status** (`proposed`, `accepted`, `superseded by ADR-NNNN`), **Date**,
  **Deciders**, **Context**, **Decision**, **Consequences**.
- An ADR is **never edited to reverse it**. It is superseded by a new one, and both
  remain readable. The previous ecosystem contradicted an accepted ADR twelve days
  later with no superseding record; that must not recur.
- A decision that contradicts an accepted ADR without superseding it SHALL fail the
  ecosystem audit.

#### Scenario: a reversal creates a record rather than erasing one
- **GIVEN** `ADR-0004` accepted, and a later decision that contradicts it
- **WHEN** the new decision is recorded
- **THEN** `ADR-0009` is created stating the reversal and its reason
- **AND** `ADR-0004` is marked `superseded by ADR-0009` and its body is left intact

#### Scenario: an orphaned contradiction is detected
- **GIVEN** tooling committed to a repository that contradicts an accepted ADR
- **WHEN** the ecosystem audit runs
- **THEN** it opens an issue naming both the ADR and the contradicting artefact
