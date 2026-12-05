module

public section

theorem ProofGraphComparator.source (p q : Prop) : p ∧ q → p := And.left

theorem ProofGraphComparator.adapter (p q : Prop) :
    (p ∧ q → p) → (q ∧ p → p) := by
  intro h hp
  exact h ⟨hp.2, hp.1⟩

theorem ProofGraphComparator.compose (p q : Prop) : q ∧ p → p :=
  ProofGraphComparator.adapter p q (ProofGraphComparator.source p q)
