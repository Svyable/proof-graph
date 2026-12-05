# Verification milestone

The current implementation inspects pinned source environments, validates their revision and dependency metadata, and parses Lean's native transitive axiom diagnostics for a repository-owned fixture. It does not yet extract canonical elaborated expression trees, independently check imported artifacts, sandbox hostile repositories, or certify external compositions.

## Commands

```sh
python -m proofgraph.snapshot records/snapshots/erdos-0514.json
python -m proofgraph.snapshot records/snapshots/erdos-0514.json --source external --checkout /path/to/pinned/checkout
python -m unittest discover -s tests -v
python scripts/check_fixture.py
```

The checkout check reads committed Git objects rather than building the project. The fixture requires elan and the exact version in lean/lean-toolchain. Its adversarial theorems deliberately use a custom axiom and sorry; they are test inputs, never research results.

The parser accepts only a single exact declaration diagnostic and rejects unknown axioms by default. An allowlist pass is not a proof certificate. Diagnostic text can be spoofed by untrusted Lean metaprograms. Never execute external builds through the trusted fixture workflow or mark a registry record verified using this parser alone.

## Case 0001

Pinned source: HongJin He's b932841ff3d80f369a5a9308b6b3e88a78dd37ee, Lean v4.35.0-rc2, Mathlib 065356127b1dc0016f66b7283ce0ce2c4055aa55. Pinned target PR head: c39e8f3eca7cd75afe23550ebdd2be1decef3faa, Lean v4.33.1, Mathlib 0df444a360eaa60ab8c11dca51a86af692955474.

The environments differ. Prefer porting the smaller adapter and exact target definitions into the external proof environment for a first composition experiment; then verify any upstream target migration separately. Do not equate a copied statement with the upstream declaration without checking definitions.

Next gate: disposable network-disabled worker with a trusted target and independent kernel replay; explicit resource limits; immutable toolchain/dependency artifacts and attestations. No external proof has been replayed here.
