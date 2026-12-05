"""Replay generated certificates using the pinned trusted Lean toolchain."""
import subprocess
import sys
import tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from proofgraph.finite import corpus,generate
from proofgraph.audit import audit_output

root=Path(__file__).resolve().parents[1]
rows=corpus()
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/"Finite.lean"
    path.write_text(generate(rows),encoding="utf-8")
    run=subprocess.run(["lean",str(path)],cwd=root/"lean",capture_output=True,text=True,timeout=180,check=True)
    for i,row in enumerate(rows):
        if row["relation"]=="unresolved":continue
        # Lean can render names relative to the current namespace.
        for name in (f"ProofGraphFinite.certificate_{i}",f"certificate_{i}"):
            try:
                result=audit_output(run.stdout+"\n"+run.stderr,name)
                break
            except ValueError:
                continue
        else:
            raise SystemExit(f"missing diagnostic for certificate {i}")
        if result["forbidden"]:
            raise SystemExit(str(result))
print("80 generated finite Boolean certificates compiled and axiom-audited.")
