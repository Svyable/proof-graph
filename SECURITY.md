# Trust boundary

All upstream source code, Lean metaprograms, generated adapters and build scripts are untrusted. Future replay must use a disposable worker with no secrets, no write credentials, bounded resources, read-only source inputs, and network isolation after dependency acquisition.

Trusted target declarations and their dependencies must be independently pinned. A successful build alone is not evidence of a valid theorem: audit transitive axioms, including sorryAx, and explicitly allowlist permitted axioms. Verify the composed theorem in a common environment; separate toolchain successes are insufficient.

The v0 scaffold has no proof-verification backend. It rejects verified statuses rather than trusting submitted JSON. Report vulnerabilities privately to the repository owner.
