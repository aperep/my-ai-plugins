# Validation — feedback

2026-10-23, meta 0.6.0. Skill SHA-256:
`27c909c82e5b3a2bbfe63076cc118f569056225fe7537ea1342bef140d041d40`.

Passed:

- `quick_validate.py` for the three public meta skills and three relocated
  internal skills;
- portable manifest validation against its declared Agent Plugins 1.0 schema,
  synchronized Codex metadata/version, and hook-target checks;
- local Markdown links and `project_docs_context.py --check`;
- `python3 -m unittest discover -s plugins/meta/scripts -p 'test_*.py'`:
  12 tests passed before and after removing the auto-evolution hook;
- `codex plugin add meta@aperep --json`: local version 0.6.0 installed;
  package files matched the checkout and only `doc-map`, `maintenance`, and
  `feedback` were discovered as public skills.

`skills-ref` was unavailable; the bundled skill-creator validator was used.
The baseline is an instruction audit. The routing and behavioral scenarios
are recorded in `triggers.md` and `cases.md`; no fresh-context model run,
model identifier, or measured behavior improvement is claimed.
