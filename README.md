# ProofGraph

**Connecting what mathematics already knows.** An open Svyable research initiative for certified cross-repository proof reconciliation.

ProofGraph discovers related statements, records provenance, and prepares Lean-checkable implications. It is not a theorem prover or a proof registry claiming unverified results.

- [Research site](https://svyable.github.io/proof-graph/) (requires Pages activation)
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

## Publishing

In Settings → Pages, select GitHub Actions as the source and run the Pages workflow. Alternatively select Deploy from a branch → main → /docs (disable the custom deployment workflow if using branch publishing).

## Status

Experimental. No verified proofs are asserted by the initial registry. Source links are references, not verification certificates.
