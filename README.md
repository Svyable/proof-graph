# ProofGraph

**Connecting what mathematics already knows.** An open Svyable research initiative for certified cross-repository proof reconciliation.

ProofGraph discovers related statements, records provenance, and prepares Lean-checkable implications. It is not a theorem prover or a proof registry claiming unverified results.

- [Research site](https://svyable.github.io/proof-graph/)
- [Architecture](docs/architecture.md) · [Roadmap](docs/roadmap.md) · [Case 0001](docs/cases/erdos-0514.md)
- [Agent mandate](AGENTS.md) · [Security](SECURITY.md)

## Quick start
```sh
python -m proofgraph validate
python -m proofgraph inspect erdos:514
python -m proofgraph gaps
python -m unittest discover -s tests -v
python -m http.server 8000 --directory docs
```

Python 3.11+; no runtime dependencies. The current scaffold validates evidence records and exposes research gaps. It does **not** replay Lean proofs or certify mathematical relations yet.

## Research toolkit

See [toolkit documentation](docs/toolkit.md) and [verification gates](docs/verification.md).

```sh
python -m proofgraph.discovery JSP-000412
python -m proofgraph.snapshot records/snapshots/erdos-0514.json
python -m proofgraph.benchmark
python -m proofgraph.api --stdio
```

These are candidate discovery and evidence tools, not a certified proof service.

See [structural encoding](docs/structural.md), [independent comparator](docs/comparator.md), and [external replay experiment](docs/replay-514.md).

## Publishing

The repository uses GitHub's native Pages branch deployment. Keep the source configured as main /docs. The legacy custom Actions workflow is manual only; do not run it unless switching to Actions-based publishing.

## Status

Experimental. No verified proofs are asserted by the initial registry. Source links are references, not verification certificates.

## License

Original work in this repository is licensed under the [Apache License, Version 2.0](LICENSE). External proofs are referenced by link and hash, not included, and keep their own licenses.
