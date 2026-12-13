"""Download the Dastkhat v1.220 release used as the Khayyam build base.

Usage: .venv/bin/python tools/fetch_upstream.py
"""

from __future__ import annotations

import shutil
import zipfile
from pathlib import Path
from urllib.request import urlretrieve

ROOT = Path(__file__).resolve().parent.parent
UPSTREAM = ROOT / "upstream" / "dastkhat"
ZIP_URL = "https://github.com/dastyar-io/dastkhat-font/releases/download/v1.220/Dastkhat-v1.220.zip"
MARKER = UPSTREAM / "Dastkhat-v1.220" / "Desktop" / "Static" / "Main" / "Dastkhat-Regular.ttf"


def main() -> None:
    if MARKER.is_file():
        print(f"already present: {MARKER}")
        return

    UPSTREAM.mkdir(parents=True, exist_ok=True)
    archive = UPSTREAM / "Dastkhat-v1.220.zip"
    print(f"downloading {ZIP_URL}")
    urlretrieve(ZIP_URL, archive)
    with zipfile.ZipFile(archive) as zf:
        zf.extractall(UPSTREAM)
    archive.unlink(missing_ok=True)
    if not MARKER.is_file():
        raise SystemExit(f"expected master missing after extract: {MARKER}")
    print(f"ready: {MARKER.parent}")


if __name__ == "__main__":
    main()
