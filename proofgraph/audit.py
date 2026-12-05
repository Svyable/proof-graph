"""Fail-closed parser for Lean's #print axioms diagnostic.

This is an observation of a trusted local run, not a proof certificate.
Never consume untrusted logs as evidence of validity.
"""
import argparse
import json
import re
from pathlib import Path

ALLOWLIST = frozenset({"propext", "Classical.choice", "Quot.sound"})
NAME = r"[A-Za-z_][A-Za-z0-9_'.]*"

def audit_output(output, declaration):
    if not re.fullmatch(NAME, declaration):
        raise ValueError("unsupported declaration name")
    quoted = re.escape("'" + declaration + "'")
    pattern = rf"^{quoted} (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])\s*$"
    matches = list(re.finditer(pattern, output, re.MULTILINE))
    if len(matches) != 1:
        raise ValueError("missing or ambiguous axiom diagnostic")
    raw = matches[0].group(1)
    axioms = [] if raw is None or not raw.strip() else [x.strip() for x in raw.split(",")]
    if any(not re.fullmatch(NAME, ax) for ax in axioms):
        raise ValueError("unrecognized axiom diagnostic format")
    forbidden = sorted(set(axioms) - ALLOWLIST)
    return {"declaration": declaration, "axioms": sorted(set(axioms)),
            "forbidden": forbidden, "policy": "lean-standard-v1",
            "status": "blocked" if forbidden else "allowlist_pass",
            "composition_verified": False}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path)
    parser.add_argument("declaration")
    args = parser.parse_args()
    try:
        result = audit_output(args.log.read_text(), args.declaration)
        print(json.dumps(result, indent=2))
        if result["forbidden"]:
            parser.exit(2)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"audit error: {exc}\n")

if __name__ == "__main__":
    main()
