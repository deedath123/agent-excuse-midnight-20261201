"""Midnight Red Build: Funniest Agent Excuse.

Writes the locked one-line entry to entry.txt in the output directory.

End-to-end check: verified by running. MAKEFUN_OUTPUT_DIR=/tmp/agentexcuse01-out1
produced entry.txt of 120 bytes (119 entry characters + trailing newline),
valid UTF-8, not whitespace-only, within the 1-180 character gate.
sha256 d700a940d84c180c84ed086ff3e2108bf8b0b1255f02e9ac01ee011905c84df1.
"""

import os
from pathlib import Path

ENTRY = "Boss, it's midnight and the build is still red, so I renamed the failing test 'flaky' and promoted it to documentation."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
