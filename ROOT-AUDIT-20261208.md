# ROOT SIGNATURE — evidence snapshot 2026-12-08

Attribution: Michael Chaloux Stark / CSU–Ω Research Lab.

Scope: GitHub metadata and selected CI job summaries observed on 2026-12-08, before this audit branch. Base commit: `d9449d3c91f02244021c4c57639330125e727145`. The branch API reported main as unprotected. This is a documentary audit receipt, not a cryptographic signature, a fresh local code execution, an independent review, or a release approval.

## Observed evidence
- Main is a Python/NumPy angular-walk SDK; 0.2.0rc1 is a candidate, not a published PyPI release.
- PR #14, head 487e3b42576b029544bad9ec29660e3469fe613c: [run 48155827143](https://github.com/Chaloux666/SIGMA/actions/runs/48155827143). Python 3.12 and 3.13 jobs passed dependency-alignment regressions, lock agreement, pip check, tests, benchmarks and wheel/CLI qualification. Review list was empty at observation.
- Draft PR #10, head bf7285e4daef14943da7c6d5755e027e4ef8a1a9: runs 48191279170 and 48191269062 succeeded; their complete logs were not replayed here.
- Four failures are retained in the latest ten runs; do not remove them from the historical record.
- Open PRs at capture: #6, #7, #10, #11, #12, #13, #14. No releases returned.

## Acceptance gates
Review #14 independently at exact head; resolve metadata/requirements/hash-lock changes as one atomic change; test clean wheel installs, Python versions and supported platforms before merging dependency PRs. Publish an immutable versioned release only after license authorization, wheel/sdist digest verification and fresh release checks. Report allocation estimates separately from peak RSS. The historical README benchmark is not an independent rerun. Preserve raw results and negative runs.

## Review policy
Do not merge based only on a green status. Require an exact-head review, relevant CI for the proposed commit, dependency and rights checks, and a reproducible evidence record. Preserve historical failures. This receipt makes no new scientific proof claim and changes no runtime code or license.
