# Structural retrieval keys

The Lean-native encoder in lean/Structural.lean recursively serializes elaborated expression constructors. It drops binder names and metadata, retains de Bruijn indices, binder kinds, constants, levels, literal values and projection indices. Fixtures exercise renamed bound variables, quantifier changes and implication direction.

The encoding is a retrieval aid scoped to a pinned environment and encoder version, not a canonical mathematical identity. It does not normalize universe parameter names, unfold aliases, resolve renamed declarations, or prove equivalence. Include exact environment metadata when hashing. Untrusted diagnostic text is not a certificate.

Run from lean/ using the pinned toolchain: lean Structural.lean.
