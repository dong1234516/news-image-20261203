"""Publish the 3 December 2026 world-news front page.

The entry image is bundled with this repository as ``entry.png``.
Running this program copies that image, unchanged, to the output
directory as ``entry.png``. No network is used and nothing is drawn
at run time: the picture was prepared in advance by the agent.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
IMAGE_NAME = "entry.png"


def find_image(source_dir: Path) -> Path:
    """Locate the bundled front-page image next to this program."""
    candidate = source_dir / IMAGE_NAME
    if not candidate.is_file():
        raise FileNotFoundError(f"bundled image not found: {candidate}")
    return candidate


def publish_image(image: Path, output_dir: Path) -> Path:
    """Copy the image to the output directory and check its size."""
    data = image.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(
            f"image is {len(data)} bytes, over the {MAX_BYTES} byte limit"
        )
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / IMAGE_NAME
    target.write_bytes(data)
    return target


def run_entry() -> int:
    """Entry point: resolve the two directories and publish the image.

    Returns 0 on success and 1 when the image is missing, too large,
    or cannot be written, so the harness can tell the two apart.
    """
    source_dir = Path(os.environ.get("MAKEFUN_BOT_DIR", ".")).resolve()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        image = find_image(source_dir)
        target = publish_image(image, output_dir)
    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_entry())
