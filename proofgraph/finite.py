"""Exact finite Boolean reconciliation and deterministic Lean certificate generation.

Scope: closed truth tables over three Boolean variables only. This is not a
general theorem prover. Generated certificates must be compiled separately.
"""
import argparse
import itertools
import json
from pathlib import Path

VARS=("a","b","c")
VALUES=tuple(itertools.product((False,True),repeat=3))

def term(mask):
    """A DNF expression representing exactly the given 8-bit truth table."""
    if not isinstance(mask,int) or not 0<=mask<256:
        raise ValueError("invalid mask")
    clauses=[]
    for i,bits in enumerate(VALUES):
        if mask & (1<<i):
            clauses.append("("+" && ".join(v if bit else f"(!{v})" for v,bit in zip(VARS,bits))+")")
    return "("+" || ".join(clauses)+")" if clauses else "false"

def relation(a,b):
    term(a);term(b)
    if a==b:return "equivalent"
    if not a & ~b:return "implies"
    if not b & ~a:return "reverse_implies"
    if not a & b:return "refutes"
    return "unresolved"

def corpus():
    """Twenty distinct examples per relation category, selected by construction."""
    quotas={k:20 for k in ("equivalent","implies","reverse_implies","refutes","unresolved")}
    rows=[]
    for a,b in itertools.product(range(1,255),repeat=2):
        kind=relation(a,b)
        if quotas[kind]:
            rows.append({"a":a,"b":b,"relation":kind})
            quotas[kind]-=1
        if not any(quotas.values()):break
    return rows

def proposition(a,b,kind):
    x,y=f"({term(a)} = true)",f"({term(b)} = true)"
    if kind=="equivalent":return f"{x} ↔ {y}"
    if kind=="implies":return f"{x} → {y}"
    if kind=="reverse_implies":return f"{y} → {x}"
    if kind=="refutes":return f"{x} → ¬ {y}"
    raise ValueError("no certificate for unresolved relation")

def generate(rows):
    lines=["/- Generated finite Boolean reconciliation fixtures. -/","namespace ProofGraphFinite"]
    for i,row in enumerate(rows):
        a,b,kind=row["a"],row["b"],row["relation"]
        if kind!=relation(a,b):
            raise ValueError("incorrect relation label")
        if kind=="unresolved":continue
        lines.extend([f"theorem certificate_{i} (a b c : Bool) : {proposition(a,b,kind)} := by",
                      "  cases a <;> cases b <;> cases c <;> decide",
                      f"#print axioms certificate_{i}"])
    lines.append("end ProofGraphFinite")
    return "\n".join(lines)+"\n"

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--lean",type=Path)
    a=p.parse_args();rows=corpus()
    if a.lean:
        a.lean.write_text(generate(rows),encoding="utf-8")
    print(json.dumps({"cases":len(rows),"generated_certificates":sum(r["relation"]!="unresolved" for r in rows),"compiled":False,"scope":"finite Boolean truth tables; not general mathematics"},indent=2))
if __name__=="__main__":
    main()
