#!/usr/bin/env python3
"""Check that files referenced from theme XML exist on disk."""
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

PATH_TAGS = {"path", "fontPath", "imagePath", "include"}
FILE_RE = re.compile(r"^[^\s<>]+\.(png|jpe?g|svg|gif|webp|ttf|otf|xml|mp4|ogg|wav|mp3)$", re.I)

root = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
missing, skipped = [], []

for xml in sorted(root.rglob("*.xml")):
    if ".git" in xml.parts:
        continue
    try:
        tree = ET.parse(xml)
    except ET.ParseError as e:
        print(f"skip {xml.relative_to(root)}: {e}")
        continue
    # Variable values expand into the consuming file, so they may be relative to the theme root.
    var_els = {c for v in tree.iter("variables") for c in v}
    for el in tree.iter():
        text = (el.text or "").strip()
        if not text or not (el.tag in PATH_TAGS or FILE_RE.match(text)):
            continue
        rel = xml.relative_to(root)
        if "${" in text:
            skipped.append(f"{rel}: {text}")
        elif not (xml.parent / text).exists() and not (el in var_els and (root / text).exists()):
            missing.append(f"{rel}: {text}")

for s in skipped:
    print(f"unresolved variable, skipped: {s}")
for m in missing:
    print(f"missing: {m}")
print(f"{len(missing)} missing, {len(skipped)} skipped")
sys.exit(1 if missing else 0)
