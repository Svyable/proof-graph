"""Inspect pinned source metadata without executing upstream code."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

SHA = re.compile(r"[0-9a-f]{40}")
TOOLCHAIN = re.compile(r"leanprover/lean4:v\d+\.\d+\.\d+(?:-rc\d+)?")

def validate_source(source):
    for field in ("revision", "mathlib"):
        if not SHA.fullmatch(source[field]):
            raise ValueError(f"invalid pinned {field}")
    if not TOOLCHAIN.fullmatch(source["toolchain"]):
        raise ValueError("invalid or unpinned toolchain")
    if not source["repository"].startswith("https://github.com/"):
        raise ValueError("expected GitHub source")
    for field in ("id", "module", "declaration", "license"):
        if not isinstance(source[field], str) or not source[field]:
            raise ValueError(f"invalid {field}")

def compare(data):
    if data["schema_version"] != "0.1" or len(data["sources"]) != 2:
        raise ValueError("expected a two-source snapshot")
    a, b = data["sources"]
    validate_source(a)
    validate_source(b)
    if a["id"] == b["id"]:
        raise ValueError("duplicate source id")
    differences = {k: [a[k], b[k]] for k in ("toolchain", "mathlib") if a[k] != b[k]}
    return {"case": data["case"], "differences": differences,
            "environment_status": "migration_required" if differences else "pins_match",
            "composition_verified": False}

def inspect_checkout(source, root):
    """Inspect committed bytes; do not run Lake or upstream scripts."""
    validate_source(source)
    root = Path(root).resolve()
    def git(*args):
        return subprocess.check_output(["git", "-C", str(root), *args], timeout=20)
    head = git("rev-parse", "HEAD").decode().strip()
    if head != source["revision"]:
        raise ValueError("checkout revision mismatch")
    toolchain = git("show", "HEAD:lean-toolchain")
    manifest = git("show", "HEAD:lake-manifest.json")
    mathlib = [p["rev"] for p in json.loads(manifest)["packages"] if p["name"] == "mathlib"]
    if toolchain.decode().strip() != source["toolchain"] or mathlib != [source["mathlib"]]:
        raise ValueError("dependency pin mismatch")
    return {"revision": head, "toolchain_sha256": hashlib.sha256(toolchain).hexdigest(),
            "manifest_sha256": hashlib.sha256(manifest).hexdigest(),
            "composition_verified": False}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--source")
    parser.add_argument("--checkout", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text())
        result = compare(data)
        if args.source or args.checkout:
            if not (args.source and args.checkout):
                raise ValueError("--source and --checkout must be supplied together")
            matches = [s for s in data["sources"] if s["id"] == args.source]
            if len(matches) != 1:
                raise ValueError("unknown source")
            result["checkout"] = inspect_checkout(matches[0], args.checkout)
        print(json.dumps(result, indent=2))
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        parser.exit(1, f"snapshot error: {exc}\n")

if __name__ == "__main__":
    main()
