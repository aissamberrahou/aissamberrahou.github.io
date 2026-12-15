"""Turn {{V:course|file|type|title}} markers in the French course pages into viewer links.

Usage:  python scripts/fr_viewer_links.py _teaching_fr/*.md

Each marker becomes /viewer/?d=<encoded>&l=fr (the viewer then shows French
navigation and returns to the French course page). Run it again after adding markers.
"""
import re
import sys

sys.path.insert(0, "scripts")
from viewer_link import viewer_link  # noqa: E402

MARK = re.compile(r"\{\{V:([^|}]+)\|([^|}]+)\|([^|}]+)\|([^}]+)\}\}")

for path in sys.argv[1:]:
    with open(path, encoding="utf-8") as f:
        text = f.read()
    new, n = MARK.subn(lambda m: viewer_link(m[1], m[2], m[3], m[4]) + "&l=fr", text)
    if n:
        with open(path, "w", encoding="utf-8") as f:
            f.write(new)
    print(f"{path}: {n} link(s)")
