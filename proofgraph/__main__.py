"""Validate and query a local evidence registry; never certify proofs."""
import argparse
import json
from pathlib import Path

STATUSES = {"candidate", "pending_replay", "conditional_unverified", "unresolved"}
RELATIONS = {"implies", "equivalent", "refutes", "reverse_implies", "conditional"}
DEFAULT = Path("records/registry.json")

def validate(data):
    if not isinstance(data, dict) or data.get("schema_version") != "0.1":
        raise ValueError("unsupported schema version")
    claims = {}
    for claim in data["claims"]:
        key = claim["id"]
        if not isinstance(key, str) or not key or key in claims:
            raise ValueError("invalid or duplicate claim id")
        if claim["status"] not in STATUSES or not claim["statement"] or not claim["sources"]:
            raise ValueError("invalid claim or unsupported certification")
        claims[key] = claim
    seen = set()
    for relation in data["relations"]:
        key = relation["id"]
        if key in seen or relation["source"] not in claims or relation["target"] not in claims:
            raise ValueError("duplicate relation or unknown endpoint")
        if relation["kind"] not in RELATIONS or relation["status"] not in STATUSES:
            raise ValueError("invalid relation or unsupported certification")
        seen.add(key)
    for gap in data["gaps"]:
        if gap["claim"] not in claims or not gap["description"]:
            raise ValueError("invalid gap")
    return data

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", type=Path, default=DEFAULT)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate")
    inspect = sub.add_parser("inspect")
    inspect.add_argument("problem")
    sub.add_parser("gaps")
    args = parser.parse_args()
    try:
        data = validate(json.loads(args.registry.read_text(encoding="utf-8")))
        if args.command == "validate":
            result = {"valid": True, "claims": len(data["claims"]), "relations": len(data["relations"]), "proof_verification": "not_implemented"}
        elif args.command == "gaps":
            result = data["gaps"]
        else:
            claims = [c for c in data["claims"] if c["problem"] == args.problem]
            if not claims:
                parser.error("unknown problem")
            ids = {c["id"] for c in claims}
            result = {"claims": claims, "relations": [r for r in data["relations"] if r["source"] in ids or r["target"] in ids], "gaps": [g for g in data["gaps"] if g["claim"] in ids]}
        print(json.dumps(result, indent=2))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"registry error: {exc}\n")

if __name__ == "__main__":
    main()
