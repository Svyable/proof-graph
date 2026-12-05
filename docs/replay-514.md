# External replay experiment

The first real replay workflow stages only the committed Erdős 514 Lean source subtree, verifies the complete dependency closure against the external manifest, and creates a separate minimal Lake project. It does not execute the external repository's Lake configuration or workflow scripts. Pinned Mathlib dependencies and their cache machinery are trusted during preparation; the external theorem modules are removed during cache acquisition and built only within a network-disabled bubblewrap namespace with a cleared environment.

The two stages audit the original external theorem and the candidate adapter independently. Diagnostic output is still untrusted evidence from a build and cannot certify a theorem. Independent kernel verification and comparison against the exact upstream statement remain mandatory. The runner has a wall-clock limit; stronger memory/process limits and protected attestations remain future work. This is an experimental workflow on disposable CI, not a hardened multi-tenant verifier.

[External source](https://github.com/hongjin-he/erdos-lean/tree/b932841ff3d80f369a5a9308b6b3e88a78dd37ee/ErdosLean/Erdos514) · [Pinned manifest](../records/snapshots/erdos-0514.json) · [Candidate adapter](../lean/Case514Candidate.lean)

No proof status is promoted by this experiment. See workflow results for observed execution status.
