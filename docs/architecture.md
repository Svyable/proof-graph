# Architecture

## First principles
Start with Python orchestration, a Lean-native verifier, versioned JSON evidence and a rebuildable SQLite projection. Do not require an LLM, vector database, hosted service or multi-agent platform. Add these only after measured need.

## Layers
1. Fetch source snapshots with exact revisions, licenses and provenance.
2. Extract elaborated Lean declarations and dependency graphs; preserve original names and context.
3. Match by explicit identifiers, fingerprints and retrieval. A match is only a candidate.
4. Build adapters in a compatible pinned environment. Record direction: equivalence, implication, reverse implication, refutation, conditional implication.
5. Replay source proof, adapter and exact target composition with an isolated Lean worker; audit transitive axioms against a versioned policy.
6. Store immutable certificate digests, environment manifests, attribution and logs. Rebuild query indexes from evidence.
7. Prepare narrowly scoped upstream patches, never automatic speculative publication.

## Data model
Problem → Claim → Declaration (source revision, toolchain, type identity). Relation joins claims; Certificate binds an exact direction and declarations; Audit records replay, axioms and policy. Gap records missing assumptions, proof dependencies or precision. Distinguish pending, rejected, conditional and verified. The initial CLI rejects verified/conditional-certified assertions because no verifier exists.

## Cross-toolchain
Replaying a source in one environment and an adapter in another does not establish composition. Port to a common pinned environment or explicitly leave compatibility unresolved. Cache keys include source, Lean, Mathlib, target, certificate and policy hashes.

## Contribution policy
Follow [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) instructions at the current target revision; use properly attributed external proof links, Palomar registration where required, and explicit limitation statements.
