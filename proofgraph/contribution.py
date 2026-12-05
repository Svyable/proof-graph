"""Generate a review dossier, never an upstream write or solved-status assertion."""
from proofgraph.__main__ import validate
from proofgraph.snapshot import compare

def prepare(registry,snapshot,problem):
    validate(registry)
    if snapshot["case"]!=problem:
        raise ValueError("snapshot case mismatch")
    claims=[c for c in registry["claims"] if c["problem"]==problem]
    if not claims:
        raise ValueError("unknown case")
    lines=[f"# Reconciliation dossier: {problem}","","**Draft only — no certified composition.**","", "## Sources and attribution"]
    for c in claims:
        lines.extend([f"- {c['id']}: {c['statement']}",f"  Status: {c['status']}."])
        if c.get("formalizer"):
            lines.append(f"  Formalizer: {c['formalizer']}")
        lines.extend(f"  - {url}" for url in c["sources"])
    lines.extend(["","## Environment comparison",f"- {compare(snapshot)['environment_status']}"])
    lines.extend(f"- {s['id']}: {s['repository']} @ {s['revision']} ({s['toolchain']}; Mathlib {s['mathlib']})" for s in snapshot["sources"])
    lines.extend(["","## Open gates","- Independent replay and axiom audit","- Exact target composition","- Confirm registration, licensing and upstream policy","- Do not change solved status or submit proof claims until gates pass"])
    return "\n".join(lines)+"\n"
