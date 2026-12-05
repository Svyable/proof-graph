"""Rank explicitly recorded blockers without inventing mathematical dependencies."""
from collections import defaultdict

def rank_gaps(registry, dependency_records):
    claims={c["id"] for c in registry["claims"]}
    by_gap=defaultdict(set)
    for edge in dependency_records:
        if edge["target"] not in claims or edge["status"] != "proposed":
            raise ValueError("expected known target and proposed dependency")
        by_gap[edge["gap"]].add(edge["target"])
    return sorted([{"gap":g,"targets":sorted(ts),"potential_unlocks":len(ts),"status":"hypothesis_only"} for g,ts in by_gap.items()],key=lambda x:(-x["potential_unlocks"],x["gap"]))
