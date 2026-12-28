"""Demonstrate detection of specific non-equivalent seeded regressions."""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MUTATIONS = {
    "double-count-shared": (
        "return max(0, a - x) + max(0, b - y) <= shared - reserve",
        "return max(0, a - x, b - y) <= shared - reserve",
    ),
    "ignore-reserve": (
        "return max(0, a - x) + max(0, b - y) <= shared - reserve",
        "return max(0, a - x) + max(0, b - y) <= shared",
    ),
    "endpoint-only": ("return peak", "return state"),
    "midpoint-only": ("if d <= a:", "if c + d <= a + b:"),
    "skip-integrity": (
        "if not hmac.compare_digest(actual, trusted_digest):",
        "if False:",
    ),
    "skip-scope": (
        'if (obj["scope"], obj["revision"], obj["subject_sha256"]) != (',
        'if False and (obj["scope"], obj["revision"], obj["subject_sha256"]) != (',
    ),
    "skip-expiry": ("if not issued <= now < expires:", "if False:"),
    "skip-revocation": ("if actual in ctx.revoked_receipts:", "if False:"),
    "self-authorize": ('"deployment_authorized": False,', '"deployment_authorized": True,'),
}


def main():
    original = (ROOT / "continuum.py").read_text(encoding="utf-8")
    detected = 0
    with tempfile.TemporaryDirectory() as work:
        path = Path(work)
        shutil.copyfile(ROOT / "test_continuum.py", path / "test_continuum.py")
        for name, (before, after) in MUTATIONS.items():
            if original.count(before) != 1:
                raise RuntimeError(f"ambiguous mutation: {name}")
            (path / "continuum.py").write_text(
                original.replace(before, after), encoding="utf-8"
            )
            shutil.rmtree(path / "__pycache__", ignore_errors=True)
            result = subprocess.run(
                [sys.executable, "-B", "-m", "unittest", "test_continuum"],
                cwd=path, capture_output=True, text=True, timeout=30, check=False,
            )
            # An import failure or crash alone does not count as killing a mutant.
            if result.returncode == 1 and "AssertionError" in result.stderr:
                detected += 1
                print(f"DETECTED {name}")
            else:
                print(f"UNDETECTED OR INVALID {name}")
    print(f"Seeded regressions detected: {detected}/{len(MUTATIONS)}")
    if detected != len(MUTATIONS):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
