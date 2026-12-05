import Lean

open Lean Elab Command

namespace ProofGraph

private def frame (s : String) : String := toString s.length ++ ":" ++ s
private def node (tag : String) (fields : List String) : String :=
  tag ++ "[" ++ String.join (fields.map frame) ++ "]"

/-- A toolchain-scoped, binder-name-insensitive representation.
Retains binder kinds, de Bruijn indices, constant names, universe levels,
literal values, and projection indices. It does not unfold definitions. -/
partial def structural : Expr → String
  | .bvar n => node "b" [toString n]
  | .fvar id => node "f" [reprStr id]
  | .mvar id => node "m" [reprStr id]
  | .sort u => node "s" [reprStr u]
  | .const n us => node "c" [reprStr n, reprStr us]
  | .app f a => node "a" [structural f, structural a]
  | .lam _ t b bi => node "l" [reprStr bi, structural t, structural b]
  | .forallE _ t b bi => node "p" [reprStr bi, structural t, structural b]
  | .letE _ t v b nd => node "e" [structural t, structural v, structural b, toString nd]
  | .lit l => node "i" [reprStr l]
  | .mdata _ e => structural e
  | .proj n i e => node "j" [reprStr n, toString i, structural e]

private def typeEncoding (n : Name) : CommandElabM String := do
  let env ← getEnv
  match env.find? n with
  | none => throwError "unknown declaration {n}"
  | some info => return structural info.type

elab "#pg_same " a:ident b:ident : command => do
  if (← typeEncoding a.getId) != (← typeEncoding b.getId) then
    throwError "unexpected structural difference"
  logInfo "PG_SAME"

elab "#pg_different " a:ident b:ident : command => do
  if (← typeEncoding a.getId) == (← typeEncoding b.getId) then
    throwError "unexpected structural collision"
  logInfo "PG_DIFFERENT"

elab "#pg_structure " a:ident : command => do
  logInfo m!"PG_STRUCTURE {a.getId}: {← typeEncoding a.getId}"

end ProofGraph

theorem pgAlpha1 (x : Nat) : x = x := rfl
theorem pgAlpha2 (y : Nat) : y = y := rfl
theorem pgQuantifier1 : ∀ x : Nat, ∃ y : Nat, x = y := fun x => ⟨x, rfl⟩
theorem pgQuantifier2 : ∃ x : Nat, ∀ y : Nat, x = x := ⟨0, fun _ => rfl⟩
theorem pgDirection1 (p q : Prop) : p ∧ q → p := And.left
theorem pgDirection2 (p q : Prop) : p ∧ q → q := And.right

#pg_same pgAlpha1 pgAlpha2
#pg_different pgQuantifier1 pgQuantifier2
#pg_different pgDirection1 pgDirection2
#pg_structure pgAlpha1
