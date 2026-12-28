# Artifact checks — 2026-10-16

Typst 0.15.1; direct compilation, not a model routing evaluation.
Both `assets/templates/*.typ` starters and `references/slides.typ` compiled
without diagnostics into the repository's ignored `output/template-check/`.
The full slide example produced 58 PDF pages; inspected its corrected
delimiter example on page 6.
The LaTeX-pattern scanner passed all three sources with zero warnings.
Agent Skills validation, manifest schema/version checks, and local Codex
installation passed.

## 2026-12-28 — math attachment binding (Typst plugin 0.2.5)

The seven-form `math-attachments.typ` compiles with Typst 0.14.2 and
0.15.1; native assertions inspect attachment content, rather than only
checking that compilation succeeds. Letter-script calls bind to the
script; a separating space keeps the argument outside. Numeric
`D_0^2(x)`, intentional `X_(v(g))`, and `frac(a,b)` are valid controls.

The LaTeX-pattern scanner reports zero warnings on the fixture; all four
scanner unit tests pass. Agent Skills validation, portable manifest
schema/version checks, documentation-map check, and local Codex plugin
installation pass. Artifact checks, not a model routing evaluation.
