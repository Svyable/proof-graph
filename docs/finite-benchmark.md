# Finite reconciliation benchmark

A deterministic 100-pair synthetic corpus contains 20 examples in each of five classes: equivalent, implies, reverse-implies, refutes, and unresolved. Classes are chosen by exact three-variable Boolean truth tables; the order prioritizes implication over refutation when several relations hold. For each of 80 positive relation labels, the generator emits a Lean proposition and an exhaustive case-split proof using decide. CI compiles and audits the generated declarations with the pinned toolchain.

This is a narrow ground-truth exercise, not a representative benchmark of mathematical conjectures, and not a claim of a verified result until the relevant CI execution passes. The 20 unresolved pairs have no listed relation under this classifier, not a general proof of mathematical independence.

Run `python -m proofgraph.finite --lean /tmp/Finite.lean` for source generation and `python scripts/check_finite.py` for actual Lean replay. No external repository is executed.
