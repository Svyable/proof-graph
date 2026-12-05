# Toolkit

Run from the repository root with Python 3.11+.

- `python -m proofgraph.discovery JSP-000412`: rebuildable SQLite catalogue and candidate search.
- `python -m proofgraph.benchmark`: measured synthetic identifier retrieval (100 queries; not a theorem-equivalence benchmark).
- `python -m proofgraph.api`: loopback-only read-only HTTP API, /search?q=..., /gaps, /registry.
- `python -m proofgraph.api --stdio`: experimental MCP-compatible stdio subset (initialize, ping, tools/list, tools/call).
- `python -m proofgraph.sandbox IMAGE@sha256:DIGEST WORKSPACE ENTRY.lean`: print a constrained Docker launch plan; does not execute or attest.
- `cd lean && lean Extract.lean`: native declaration-type diagnostic, toolchain-specific rather than canonical.

The case 514 candidate port is in lean/Case514Candidate.lean. It requires a compatible external workspace and has not been replayed. The target declaration must still be independently reconciled against its original toolchain. Do not run untrusted builds on the host.

Evidence digests preserve integrity, not authenticity or truth. The contribution generator prepares local drafts only. Proposed dependency rankings are explicitly hypothetical. Catalogue crosswalks are curated; live source crawlers, Palomar ingestion, canonical expression serialization, independent kernel replay, production-grade sandbox validation, and a genuine mathematical benchmark remain outstanding.
