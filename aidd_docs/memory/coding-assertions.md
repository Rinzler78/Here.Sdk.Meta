# Coding Assertions

## Gates

| Command | When | Proves |
| --- | --- | --- |
| `git submodule update --init --recursive` | after clone | Submodules resolve at their pinned commits. |
| `git log --show-signature -1` | before opening a pull request | The commit is signed, as the ruleset requires. |

## Prerequisites

- Git with SSH commit signing configured per clone.
- `gh` authenticated, to open and merge pull requests.
- No pre-commit hook runs in this repository today. The specification requires four blocking checks per language, with no bypass.
- The specification requires English everywhere, checked by cspell.

## Accepted design rules

- Bindings faithfully project the native API; wrappers own resource lifetime and idiomatic C# contracts.
- Use value objects for domain units and invariants; technical primitives remain valid.
- Component services may use explicit DI lifetimes. Global mutable state and service locators are prohibited.
- Portable internal behaviour is covered by the same applicable quality gates as published behaviour.
- The accepted CI policy, including differential gates and counterfactual regression proof, is specified in OpenSpec and remains subject to implementation and acceptance.
