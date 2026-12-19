# SIGMA — receipts and replay · 2026-12-19

- Qualified PR #24 head `754cd27afd89789a0163b342e2e5fe7f185efe85`: [GitHub Actions 50537347064](https://github.com/Chaloux666/SIGMA/actions/runs/50537347064), two Linux Python jobs and the PR macOS/Windows replays, all successful.
- Merge of #24: `313873b7df69208e806b09158e559a15de815b59`. A PR receipt is not evidence for the merge SHA.
- MIT candidate `0bde5a8475db7c0895c28d2bcb2120b4883f0c18`: 21 runtime tests and 11 tool tests passed locally; dependency-pin alignment passed. The license and packaging metadata do not establish a new benchmark or a registry publication.

Replay from a pinned checkout with its documented Python and NumPy lock:

```sh
python -m tools.verify_dependency_alignment
python -m unittest discover -s tools -p 'test_*.py' -v
python -m unittest discover -v
```

The runtime suite covers seeded generation, budgets, geometry, CLI, input rejection and an exact lattice oracle. Refer to each new workflow for wheel and platform evidence.
