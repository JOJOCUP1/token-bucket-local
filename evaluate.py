#!/usr/bin/env python3
"""Reward function for the token-bucket RL environment.

Runs the task's test suite against whatever implementation currently sits in
``src/`` and prints a sparse binary reward as a single JSON object on stdout:

    reward = 1.0  iff every `fail_to_pass` test passes AND every `pass_to_pass`
                  test still passes
    reward = 0.0  otherwise
"""

from __future__ import annotations

import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))


def run_marker(marker: str) -> bool:
    completed = subprocess.run(
        [sys.executable, "-m", "pytest", "-m", marker, "-q"],
        cwd=ROOT,
    )
    return completed.returncode == 0


def main() -> int:
    fail_to_pass_ok = run_marker("fail_to_pass")
    pass_to_pass_ok = run_marker("pass_to_pass")
    reward = 1.0 if fail_to_pass_ok and pass_to_pass_ok else 0.0

    print(json.dumps({
        "reward": reward,
        "fail_to_pass": "passed" if fail_to_pass_ok else "failed",
        "pass_to_pass": "passed" if pass_to_pass_ok else "failed",
    }))
    return 0 if reward == 1.0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
