"""Stage only the pinned external Lean source subtree, never upstream build scripts."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

root=Path(__file__).resolve().parents[1]
snapshot=json.loads((root/"records/snapshots/erdos-0514.json").read_text())["sources"][0]
source=Path(sys.argv[1]).resolve()
dest=Path(sys.argv[2]).resolve()
if not dest.is_dir() or (dest/"ErdosLean").exists():
    raise SystemExit("expected fresh prepared dependency workspace")
def git(*args):
    return subprocess.check_output(["git","-C",str(source),*args],timeout=30)
if git("rev-parse","HEAD").decode().strip()!=snapshot["revision"]:
    raise SystemExit("wrong external revision")
manifest=json.loads(git("show","HEAD:lake-manifest.json"))
actual=json.loads((dest/"lake-manifest.json").read_text())
def pins(m):
    return {p["name"]:(p["rev"],p["url"]) for p in m["packages"]}
if pins(manifest)!=pins(actual):
    raise SystemExit("dependency closure mismatch")
if git("show","HEAD:lean-toolchain").decode().strip()!=snapshot["toolchain"]:
    raise SystemExit("wrong source toolchain")
prefix="ErdosLean/Erdos514/"
paths=git("ls-tree","-r","--name-only","HEAD",prefix).decode().splitlines()
if not paths:
    raise SystemExit("no pinned sources")
for path in paths:
    if not path.startswith(prefix) or not path.endswith(".lean") or ".." in Path(path).parts:
        raise SystemExit("unexpected source path")
    out=dest/path
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_bytes(git("show",f"HEAD:{path}"))
shutil.copyfile(root/"lean/Case514Candidate.lean",dest/"Candidate.lean")
(dest/"SourceAudit.lean").write_text("import ErdosLean.Erdos514.Main\n#print axioms Erdos514.erdos_514\n")
print(f"Staged {len(paths)} committed Lean files; no upstream build scripts copied.")
