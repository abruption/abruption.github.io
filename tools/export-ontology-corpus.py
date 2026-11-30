#!/usr/bin/env python3
"""Export corpus sources selected by the published Jekyll build."""
import json
from pathlib import Path
import re
import subprocess

site = Path("_site")
manifest = site / "ontology-corpus-sources.json"
raw_paths = json.loads(manifest.read_text(encoding="utf-8"))
if not isinstance(raw_paths, list) or not 1 <= len(raw_paths) <= 500:
    raise SystemExit("Invalid Jekyll post manifest")

revision = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
if not re.fullmatch(r"[0-9a-f]{40}", revision):
    raise SystemExit("Invalid checkout revision")

names = set()
posts = []
for path in raw_paths:
    if not isinstance(path, str) or not re.fullmatch(r"_posts/[^/\\\x00]+\.md", path):
        raise SystemExit("Unsupported post source path")
    name = Path(path).name
    if name in names or not Path(path).is_file() or Path(path).is_symlink():
        raise SystemExit("Duplicate or non-regular post source")
    raw = subprocess.check_output(["git", "show", f"{revision}:{path}"])
    if not 1 <= len(raw) < 45000:
        raise SystemExit("Published post exceeds the corpus source limit")
    posts.append({"path": name, "source": raw.decode("utf-8")})
    names.add(name)

posts.sort(key=lambda post: post["path"])
data = json.dumps(
    {"version": 1, "commit_sha": revision, "posts": posts},
    ensure_ascii=False,
    separators=(",", ":"),
).encode("utf-8")
if len(data) > 2 * 1024 * 1024:
    raise SystemExit("Corpus exceeds the published feed limit")

(site / "ontology-corpus.json").write_bytes(data + b"\n")
manifest.unlink()
print(f"Exported {len(posts)} published source files")
