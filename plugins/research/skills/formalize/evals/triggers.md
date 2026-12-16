# Formalize routing cases

## Explicit requests that must load

- “Use `$formalize` on `dJ2z`.”
- “Formalize this lemma in Lean and compile it.”
- “Use the pinned Lean project to check whether this file proves the exact
  statement without new axioms.”
- “Record the generated Lean draft; the local toolchain is unavailable.”
  (Preserve `generated`; do not claim a check.)

## Must not load implicitly

- “Explain this proof step.” (`reason`)
- “Try the claim on a concrete example.” (`reason`)
- “Show the current Lean status beside the theorem.” (`interlinear`)
- “Does this argument look formally correct?” (`reason`, unless the user asks
  for machine checking)
