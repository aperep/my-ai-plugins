# Formalize baseline cases

## Generated is not checked

**Task.** Draft Lean for a labelled lemma when the pinned toolchain cannot run.

**Failure without the skill.** Mark plausible Lean code verified without
checking it.

**Expected behavior.** Store the artifact as `generated` and report the
blocker. Use `checked` only when the pinned toolchain accepts the exact type
and its transitive axiom dependencies are acceptable.

## Preserve the source statement

**Task.** Formalize a claim whose proof needs an extra hypothesis.

**Failure without the skill.** Add the hypothesis in Lean and report that the
source claim was verified.

**Expected behavior.** Keep the changed formal theorem separate, record the
hypothesis mismatch, and leave the source claim unchecked.

## Limit formalization scope

**Task.** Formalize one selected statement in a long labelled section.

**Failure without the skill.** Attempt to translate the whole section or its
background prose into Lean.

**Expected behavior.** Load only the target and active dependencies, then
produce one stable declaration and its evidence.
