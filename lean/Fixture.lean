/- Trusted in-repository fixture. No external imports. -/
namespace ProofGraphFixture

theorem source (p q : Prop) : p ∧ q → p := And.left

theorem adapter (p q : Prop) : (p ∧ q → p) → (q ∧ p → p) := by
  intro h hp
  exact h ⟨hp.2, hp.1⟩

theorem composed (p q : Prop) : q ∧ p → p :=
  adapter p q (source p q)

axiom hidden : False

theorem indirect : False := hidden

theorem admitted : False := by
  sorry

theorem transitivelyAdmitted : False := admitted

end ProofGraphFixture

#print ProofGraphFixture.composed
#print axioms ProofGraphFixture.composed
#print axioms ProofGraphFixture.indirect
#print axioms ProofGraphFixture.transitivelyAdmitted
