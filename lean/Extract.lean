import Lean

open Lean Elab Command

namespace ProofGraph
/-- Extract an elaborated declaration type from the current environment.
The representation is toolchain-specific diagnostic data, not canonical equivalence. -/
elab "#pg_extract " decl:ident : command => do
  let env ← getEnv
  match env.find? decl.getId with
  | none => throwError "unknown declaration"
  | some info =>
    logInfo m!"PG_DECL {decl.getId}: {repr info.type}"

end ProofGraph

#pg_extract And.left
#pg_extract And.right
