# SIGMA 0.2.0rc1

Install the CI wheel in an isolated environment with the recorded NumPy version. `csu-sigma --steps 1000 --seed 42` exercises the installed CLI. The array payload envelope is a conservative planning estimate, not an operating-system RSS guarantee. The existing list interface remains unchanged. Distribution hashes are integrity receipts, not identity signatures. Original SIGMA code is licensed under [MIT](LICENSE). No package-index publication or production support implied.

## Qualification and comparability

- Start from the exact checkout validated by the [workflow](.github/workflows/qualification.yml), not a moving badge. Run `python -m tools.verify_dependency_alignment` before interpreting measurements.
- The [Linux SDK lock](ci-linux-x86_64.lock) is for the candidate wheel build and SDK tests; the [benchmark platform lock](benchmark-platform.lock) is for the benchmark lane. Neither certifies timing equivalence across machines.
- Keep the seed, steps, mode, Python/NumPy version, machine, memory metric and whether preparation was counted. A CLI final-coordinate result is not an array-producing benchmark. Publish budget refusals alongside successes.
- [PR #22](https://github.com/Chaloux666/SIGMA/pull/22) adds cross-platform lock verification. Its merge is a maintenance event, not a new timing result, license grant or package-index release.
