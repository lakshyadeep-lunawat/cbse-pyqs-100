import json
from pathlib import Path

ROOT = Path(".")
SKIP_DIRS = {".git", ".github", "__pycache__"}
SKIP_FILES = {"index.html", "files.json", "generate_manifest.py", "sync.sh", ".nojekyll", ".gitignore"}

def build_tree(path: Path):
    node = {
        "name": path.name if path != ROOT else "",
        "path": "" if path == ROOT else path.as_posix(),
        "type": "dir",
        "children": []
    }
    for entry in sorted(path.iterdir(), key=lambda e: (e.is_file(), e.name.lower())):
        if entry.name.startswith("."):
            continue
        if entry.is_dir():
            if entry.name in SKIP_DIRS:
                continue
            node["children"].append(build_tree(entry))
        else:
            if entry.name in SKIP_FILES:
                continue
            node["children"].append({
                "name": entry.name,
                "path": entry.as_posix(),
                "type": "file",
                "ext": entry.suffix.lower()
            })
    return node

tree = build_tree(ROOT)
Path("files.json").write_text(json.dumps(tree, indent=2, ensure_ascii=False), encoding="utf-8")
print("Updated files.json")
