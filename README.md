# SIGMA — Bounded seeded angular random walks

![SIGMA — Marches angulaires · graines · ressources](assets/research-cover.svg)

[Dossier technique](docs/SIGMA-CAPACITES.md) · [Licence MIT](LICENSE)

A small Python/NumPy research SDK for reproducible planar angular walks with a configurable array-payload budget. Developed by Michael Chaloux Stark, CSU–Ω Research Lab.

[![Qualification](https://github.com/Chaloux666/SIGMA/actions/workflows/qualification.yml/badge.svg)](https://github.com/Chaloux666/SIGMA/actions/workflows/qualification.yml) · [Research lab](https://github.com/Chaloux666/michael-chaloux-stark) · [Candidate release](RELEASE-CANDIDATE.md) · [Contributing](CONTRIBUTING.md)

[Dossier de publication](PUBLICATION-RECORD.md)

## Quick start — Linux x86-64, Python 3.12/3.13

From a checkout of this repository, create an isolated environment:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --only-binary=:all: --require-hashes -r ci-pip.lock
python -m pip install --require-hashes -r ci-linux-x86_64.lock
python -m pip wheel --no-deps --no-build-isolation -w dist .
python -m pip install --no-deps dist/csu_sigma-0.2.0rc1-py3-none-any.whl
csu-sigma --steps 100000 --seed 42
```

```python
from sigma_csu import walk
x, y, receipt = walk(100000, seed=42, budget_bytes=8 * 1024 * 1024)
print(receipt)
```

The release candidate is built in CI; it is not published on PyPI. Original SIGMA code is licensed under [MIT](LICENSE). External dependencies retain their own licenses. The memory budget is an array-payload planning estimate, not an OS-level RSS guarantee.

## What it computes

Each unit step is chosen from three directions: 0, +π/3, −π/3. The historical `generate_fractal` name is retained for compatibility. This is an angular random walk, not proof of a fractal dimension, quantum process or cognitive system.

Three interfaces: the historical list implementation, seeded vectorized list output (`generate_fractal_fast`), and segmented array output (`walk`). The segmented planner rejects insufficient budgets.

The CLI computes only the final coordinate with one reusable block buffer. Its JSON plan and budget validation still describe the equivalent array-output walk.

## Measured evidence — 8 December 2026

On one Linux x86-64 Python 3.12 / NumPy 2.2.6 CI runner, one million array-output steps: direct NumPy baseline 31.115 ms, segmented 30.770 ms, adaptive 27.185 ms. Traced allocations: 32.00 MB, 16.10 MB, 28.78 MB respectively. Seven repetitions per engine; traced allocations are not RSS. [Exact CI evidence](https://github.com/Chaloux666/SIGMA/actions/runs/48130382929). Results are scoped to the measured workload and runner.

The candidate wheel qualification includes historical tests, deterministic fuzzing, four targeted mutation controls, coverage, and a two-build byte equality check. [Qualification run](https://github.com/Chaloux666/SIGMA/actions/runs/48130783370).

Reproduce:
```bash
python -m tools.verify_dependency_alignment
python -m unittest discover -s tools -v
python -m unittest discover -v
python -m benchmark_adaptive
python -m mutation_sigma
```

## Research and collaboration

[Project atlas](https://github.com/Chaloux666/michael-chaloux-stark/blob/main/research/PROJECTS.md) · [Evidence](https://github.com/Chaloux666/michael-chaloux-stark/blob/main/research/EVIDENCE.md) · [Security](SECURITY.md).

Report a reproducible counterexample with seed, environment, expected output and exact commit. Historical [description](https://github.com/Chaloux666/SIGMA/blob/8b8a5342db390b00fa90e9553a7f9b60664b12ae/README.md) and prior revisions are retained in Git. No private corpus material is included.

The alignment check compares the NumPy pin in the package metadata and requirements with both Linux and cross-platform benchmark locks. Wheel hashes can differ by platform. Use the hash-checked installation above to verify downloaded wheels.
