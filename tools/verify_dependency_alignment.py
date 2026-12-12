"""Fail-closed release dependency alignment: metadata, requirements and hash lock.

Does not replace a vulnerability scan or verify wheel authenticity by itself.
"""
from __future__ import annotations
import json
import pathlib
import re
import tomllib

ROOT = pathlib.Path(__file__).resolve().parents[1]
PIN = re.compile(r"^[A-Za-z0-9_.-]+==[A-Za-z0-9][A-Za-z0-9._+!-]*$")
SHA256 = re.compile(r"--hash=sha256:[0-9a-fA-F]{64}")

def package_name(spec: str) -> str:
    return re.sub(r"[-_.]+", "-", spec.split("==", 1)[0].lower())


def parse_lock(lock: str, issues: list[str]) -> dict[str, str]:
    records = {}
    for line in lock.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        fields = line.split()
        spec = fields[0]
        if not PIN.fullmatch(spec):
            issues.append("unrecognized lock requirement: " + spec)
            continue
        name = package_name(spec)
        if name in records:
            issues.append("duplicate lock entry for " + name)
        records[name] = spec
        hashes = fields[1:]
        if not hashes or not all(SHA256.fullmatch(token) for token in hashes):
            issues.append("missing or malformed SHA-256 hash for " + name)
    return records


def validate(pyproject: str, requirements: str, lock: str, platform_lock: str | None = None) -> list[str]:
    issues = []
    try:
        data = tomllib.loads(pyproject)
    except (tomllib.TOMLDecodeError, ValueError) as exc:
        return ["invalid pyproject.toml: " + str(exc)]
    requirements_lines = [s.strip() for s in requirements.splitlines() if s.strip() and not s.lstrip().startswith("#")]
    if any(not isinstance(data.get(key), dict) for key in ("project", "build-system")):
        return ["missing or invalid project/build metadata"]
    deps = data.get("project", {}).get("dependencies", [])
    build = data.get("build-system", {}).get("requires", [])
    if not isinstance(deps, list) or not isinstance(build, list):
        return ["invalid project/build dependency arrays"]
    if not deps or not build:
        issues.append("empty direct dependency list")
    if not all(isinstance(x, str) and PIN.fullmatch(x) for x in deps + build + requirements_lines):
        issues.append("only exact direct == pins are supported")
    if sorted(requirements_lines) != sorted(deps):
        issues.append("requirements.txt differs from project.dependencies")
    records = parse_lock(lock, issues)
    for spec in deps + build:
        if not isinstance(spec, str) or "==" not in spec:
            continue
        name = package_name(spec)
        if records.get(name) != spec:
            issues.append("lock mismatch for " + name + ": expected " + spec)
    if platform_lock is not None:
        platform = parse_lock(platform_lock, issues)
        if set(platform) != {"numpy"} or platform.get("numpy") not in deps:
            issues.append("benchmark-platform.lock must match the direct NumPy pin")
    return issues


def audit(root=ROOT):
    issues = validate(
        (root / "pyproject.toml").read_text(encoding="utf-8"),
        (root / "requirements.txt").read_text(encoding="utf-8"),
        (root / "ci-linux-x86_64.lock").read_text(encoding="utf-8"),
        (root / "benchmark-platform.lock").read_text(encoding="utf-8"),
    )
    return {"schema": "SIGMA-DEPENDENCY-ALIGNMENT/1", "ok": not issues, "issues": issues, "scope": "direct pin and SHA-256 format consistency across Linux and benchmark locks"}

if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["ok"] else 1)
