"""Use independent kernels from the exact installed Lean distribution."""
import json
import subprocess
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parent
prefix = Path(subprocess.check_output(["lean", "--print-prefix"], cwd=root, text=True).strip())
for name in ("lake", "leanexport", "leanchecker", "nanoda_bin", "con-ron"):
    if not (prefix / "bin" / name).is_file():
        raise SystemExit(f"pinned toolchain missing required verifier: {name}")
config = json.loads((root / "comparator.json").read_text())
if "external_kernels" in config:
    raise SystemExit("unexpected external kernel override")
config.pop("enable_nanoda", None)
config["external_kernels"] = {
    "nanoda": [str(prefix / "bin" / "nanoda_bin")],
    "con-ron": [str(prefix / "bin" / "con-ron")],
}
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "comparator.json"
    path.write_text(json.dumps(config))
    subprocess.run(["lake", "comparator", "--config", str(path)], cwd=root, check=True, timeout=600)
