"""Run only the repository-owned Lean fixture and check actual diagnostics."""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from proofgraph.audit import audit_output

root = Path(__file__).resolve().parents[1]
run = subprocess.run(["lean", "Fixture.lean"], cwd=root / "lean", capture_output=True, text=True, timeout=120, check=True)
print(run.stdout)
print(run.stderr)
for name, expected in (("composed", []), ("indirect", ["ProofGraphFixture.hidden"]), ("transitivelyAdmitted", ["sorryAx"])):
    result = audit_output(run.stdout + "\n" + run.stderr, "ProofGraphFixture." + name)
    if result["forbidden"] != expected:
        raise SystemExit(f"unexpected axiom result: {result}")
print("Trusted fixture checks passed; no external theorem certified.")
