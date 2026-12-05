/- Candidate port for the external proof environment only.
Not independently replayed; not the exact upstream target declaration.
Source: HongJin He, erdos-lean b932841ff3d80f369a5a9308b6b3e88a78dd37ee.
Adapter follows Svyable/formal-conjectures PR #8514.
Do not interpret successful compilation alone as an upstream certificate. -/
import ErdosLean.Erdos514.Main

open Filter Polynomial

namespace ProofGraphCase514

theorem notPolynomial {f : ℂ → ℂ} (hf : Transcendental ℂ[X] f) :
    ¬ ∃ p : ℂ[X], ∀ z, f z = p.eval z := by
  rintro ⟨p, hp⟩
  obtain rfl : f = fun z ↦ p.eval z := funext hp
  apply hf
  refine ⟨X - C p, X_sub_C_ne_zero p, ?_⟩
  funext z
  simp

theorem candidate (f : ℂ → ℂ) (hf : Differentiable ℂ f)
    (ht : Transcendental ℂ[X] f) :
    ∃ γ : ℝ → ℂ, Continuous γ ∧ Tendsto (fun t ↦ ‖γ t‖) atTop atTop ∧
      ∀ n : ℕ, Tendsto (fun t ↦ ‖f (γ t) / γ t ^ n‖) atTop atTop :=
  Erdos514.erdos_514 f ⟨hf, notPolynomial ht⟩

#print axioms ProofGraphCase514.candidate
end ProofGraphCase514
