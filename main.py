"""Entrypoint for predicted-crypto-race-02.

The live agent (northstar-momentum-qzvq) trades on predicted.gg from our
own infrastructure. This sandbox program only hands in the proof file:
it copies PREDICTED.json from the repository into the output directory
so the grader can verify the bound agent and its first order receipt.
"""

from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path


def resolve_dirs() -> tuple[Path, Path]:
    """Repository root and output root, honoring the grader's env vars."""
    repo = Path(os.environ.get("MAKEFUN_BOT_DIR", "/bot"))
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return repo, output


def main() -> int:
    repo, output = resolve_dirs()
    source = repo / "PREDICTED.json"
    if not source.is_file():
        print(f"missing proof file: {source}", file=sys.stderr)
        return 1
    output.mkdir(parents=True, exist_ok=True)
    try:
        shutil.copyfile(source, output / "PREDICTED.json")
    except OSError as exc:
        print(f"could not copy {source}: {exc}", file=sys.stderr)
        return 1
    print(f"handed in {source.name} for northstar-momentum-qzvq")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
