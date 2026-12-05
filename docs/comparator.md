# Independent verification fixture

The comparator subproject separates the trusted Challenge statement from the Solution implementation, explicitly restricts permitted axioms and requests NanoDa replay. This is a repository-owned demonstration, not a verifier for arbitrary upstream repositories.

The configuration follows the published [Palomar template](https://github.com/PalomarRegistry/PalomarTemplate/blob/main/comparator.json) and [Lean Lake comparator documentation](https://lean-lang.org/doc/reference/latest/Build-Tools-and-Distribution/Lake/). The Challenge admission is intentional: it states the target, not a result. Solution does not import Challenge.

Run from lean/comparator using its exact toolchain and supported sandbox:

```sh
lake update
lake comparator --config comparator.json
```

Do not disable sandboxing to make CI pass. If a runner cannot establish the isolation boundary or an independent kernel cannot run, record the blocker. The first CI run is required before reporting this fixture as passing. A controlled fixture does not independently verify Erdős 514.

For an external proof: freeze trusted target and dependencies separately; acquire a reviewed pinned dependency closure; build the untrusted solution in a disposable sandbox; run Comparator using protected configuration and independently replay; bind the resulting evidence to exact source, statement, toolchain, policy and artifact digests. No external source is executed by this workflow.
