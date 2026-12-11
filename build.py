#!/usr/bin/env python3
"""Regenerate the files derived from skills/socratic-tutor/SKILL.md.

    python3 build.py          # after editing SKILL.md
    python3 build.py --check  # exit 1 if anything is stale

Writes:
  output-styles/socratic-tutor.md  the plugin's output style (plugins need a real file, not a symlink)
  socratic-tutor.zip               the claude.ai upload (contains the socratic-tutor/ folder)
"""

import io
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NAME = "socratic-tutor"
SKILL = ROOT / "skills" / NAME / "SKILL.md"
STYLE = ROOT / "output-styles" / f"{NAME}.md"
ZIP = ROOT / f"{NAME}.zip"

STYLE_HEADER = f"""---
name: {NAME}
description: Short chat-style Socratic tutoring, 1-2 sentences per reply
---
"""


def build():
    text = SKILL.read_text()
    m = re.match(r"^---\n.*?\n---\n", text, re.S)
    if not m:
        sys.exit(f"{SKILL}: missing frontmatter")
    style = STYLE_HEADER + text[m.end():]

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        # Fixed timestamps so the ZIP only changes when SKILL.md does.
        for arcname, data in ((f"{NAME}/", b""), (f"{NAME}/SKILL.md", text.encode())):
            info = zipfile.ZipInfo(arcname, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o40755 if arcname.endswith("/") else 0o100644) << 16
            zf.writestr(info, data)
    return {STYLE: style.encode(), ZIP: buf.getvalue()}


def main():
    outputs = build()
    if "--check" in sys.argv[1:]:
        stale = [p.name for p, data in outputs.items() if not p.exists() or p.read_bytes() != data]
        if stale:
            sys.exit(f"stale: {', '.join(stale)} (run: python3 build.py)")
        print("ok: generated files are up to date")
        return
    for path, data in outputs.items():
        path.parent.mkdir(exist_ok=True)
        if path.is_symlink():
            path.unlink()
        path.write_bytes(data)
        print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
