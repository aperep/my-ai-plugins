---
name: formalize
description: >
  Formalize or verify a selected statement in the project's local Lean toolchain.
  Use only for an explicit request for Lean, formalization, or machine-checked
  proof. Not for informal explanation, examples, or gap analysis.
---

# Formalize a selected claim

Identify the exact claim and assumptions. For a paper-sized request, map the
published results and external proof dependencies, then choose a small first
target with the user. Exclude commented-out source material from that map.

## Inputs and evidence

For labelled documents, read the target `\itag`, its `context` comment, and the
earlier tagged source lines it explicitly invokes. Record the target and source
location; report missing context instead of guessing it.

Keep generated artifacts outside the source document:

- Lean source with a stable declaration name;
- the exact Lean version or pinned project revision;
- checker output or a concise failure log.

## Local Lean verification

Use the project's pinned Lean toolchain and dependencies. Prepare the Lean
declaration locally. If the toolchain is unavailable, preserve the draft as
`generated` and report the blocker; do not mark it `checked`.

1. Review the candidate's imports, definitions, and statement. Keep the
   trusted project's Lake files and toolchain. Inspect unfamiliar executable
   Lean metaprogramming before compiling.
2. In a separate contract file, state the intended type independently and
   prove it using the candidate declaration. Add `#print axioms` for the
   candidate (and the contract) to check transitive assumptions.
3. Run `lake build` and
   `lake env lean -DwarningAsError=true Contract.lean`. A successful build
   alone is not enough. Reject `sorryAx` and newly introduced axioms; Lean's
   usual `propext`, `Classical.choice`, and `Quot.sound` are acceptable.
   Report any other trust dependency rather than claiming an unconditional
   proof.
4. Preserve the checker output, including axiom output, and record the
   declaration, source location, pinned versions, and checked-file hashes.
   A Lean check establishes the formal statement; reviewing how it represents
   the paper remains a separate mathematical task.

## Result states

Use one typed interlinear comment for the target:

- `\ic{id}{formal}[planned]{...}`: target and route identified;
- `\ic{id}{formal}[generated]{...}`: unchecked generated code;
- `\ic{id}{formal}[checked]{...}`: the declaration passed the named toolchain;
- `\ic{id}{formal}[failed]{...}`: useful checker diagnostic.

For `checked`, include the Lean file, declaration, and toolchain in the comment.
Preserve the source claim: report added hypotheses, weakened conclusions,
counterexamples, and translation mismatches explicitly. Update the sidecar
only after preserving the evidence artifact; examples and citations are not
formal verification.
