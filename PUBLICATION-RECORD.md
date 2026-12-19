# Candidate publication record / Reçu de publication

Version 0.2.0rc1 remains a candidate. The qualified Linux wheel is built twice and compared byte-for-byte in qualification CI. Distribution SHA256 is an integrity receipt, not a digital signature or identity certificate. Original SIGMA code is licensed under [MIT](LICENSE). No GitHub Release, PyPI submission or DOI is asserted; review redistribution notices for the exact package.

Historical cross-platform replay: Python 3.13, NumPy 2.2.6, Linux x86-64, macOS ARM64 and Windows x86-64 runner targets. Each installed wheel hash is pinned from https://pypi.org/project/numpy/2.2.6/. Nine deterministic public synthetic workloads, seven alternating repetitions, independent integer oracle, raw timing samples, platform identification, seed stream digest. Not a benchmark on real-world external datasets. The historical measurements retain their original dependency versions.

Suggested metadata: SIGMA — Bounded seeded angular random walks with segmented NumPy execution. Topics: random-walk, computational-geometry, numpy, reproducible-research, benchmarking. 

## Exact candidate qualification

The earlier candidate commit `7c9e60f7862bf101a399165ea945a5f0a336eaea` passed [qualification run 48153785892](https://github.com/Chaloux666/SIGMA/actions/runs/48153785892): Linux Python 3.12 and 3.13, Windows and macOS replay jobs, installed CLI, independent integer oracle and hash-locked NumPy. These observations are scoped to that commit; subsequent revisions must be replayed. Before distribution: review the exact candidate and dependencies, confirm license and third-party notices, record the distribution SHA-256 and publish a versioned release only after approval. This note does not create a release; the license text is in [LICENSE](LICENSE).

## NumPy 2.5.5 qualification

The lockfiles on main now target NumPy 2.5.5. [PR qualification 48890954571](https://github.com/Chaloux666/SIGMA/actions/runs/48890954571) covered Linux Python 3.12 and 3.13 and the macOS and Windows replays. [Main qualification 48891122392](https://github.com/Chaloux666/SIGMA/actions/runs/48891122392) built the integrated candidate at `fc5e6b1cfc657f994c027badf027ad5d21566129`. Use the wheel and dependency locks from the same revision when reproducing a candidate.
