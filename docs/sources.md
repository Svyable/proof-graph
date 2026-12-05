# Source acquisition and reconciliation

The metadata CLI retrieves bounded public HTTPS responses without executing upstream code. GitHub source retrieval requires a full commit SHA and records the SHA-256 of returned bytes. It supports raw files for Formal Conjectures, Mathlib and Erdős; structured extraction for JSP headings and field tables; and a bounded, uninterpreted Palomar search response.

```sh
python -m proofgraph.sources jsp f6ef7124a8569d2549c2614c6cf64e8da9b32d5e problems/catalog-0401-0500.md
python -m proofgraph.sources github teorth/erdosproblems 5525b0dc836dc3d62927bf5891be1475262bd70b data/problems.yaml
python -m proofgraph.sources palomar JSP-000412
```

Palomar endpoint identified from its [public client source](https://github.com/PalomarRegistry/PalomarWeb/blob/main/assets/registry-loading.mjs) and [origin configuration](https://github.com/PalomarRegistry/PalomarWeb/blob/main/assets/security.mjs). Live connectivity and response schema require integration testing. No registration or absence is inferred from a failed fetch.

At the pinned JSP catalogue revision, JSP-000412 reports Open and no Lean proof. The independently published HongJin He proof is counterevidence, not yet a certified correction; see records/discrepancies.json. Respect source licensing and distinguish catalogue status from mathematical status.

Reuse [Palomar's submission and Comparator policy](https://palomar-registry.org/how-to-submit) for independently checked registrations rather than inventing a verification kernel. Do not submit on another formalizer's behalf without authority.
