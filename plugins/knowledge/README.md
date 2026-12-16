---
parent: README.md
---

# Knowledge

Reusable operations for knowledge in vaults, Git repositories, clouds, and
private stores. Paths, schemas, and lifecycles stay in the consuming storage.

- [find](skills/find/SKILL.md): source-mapped retrieval with explicit coverage.
- [knowledge-rule](skills/knowledge-rule/SKILL.md): placement, capture, and sharing without relocation.
- [move](skills/move/SKILL.md): safe relocation and source retirement.
- [process-inbox](skills/process-inbox/SKILL.md): classify and process inbox series.
- [audit-knowledge](skills/audit-knowledge/SKILL.md): findings and proposed diffs.
- [agent-charter](skills/agent-charter/SKILL.md): repository blueprints for attached agents and reconciliation with runtime Markdown.

[Storage boundaries](skills/knowledge-rule/references/storage-boundaries.md)
is shared guidance, not a separately routed skill. For a link, copy, or
excerpt, use `knowledge-rule`; for relocation, use `move`; for inbox triage,
use `process-inbox`. `agent-charter` stays with the knowledge storage
whose attached agent it describes.

Use with `meta` for documentation conventions and repository maintenance.
If no `meta:*` skill is available, warn once and use the available local
instructions.
No Obsidian dependency, storage connector, or background scheduler is bundled.

The root `plugin.json` packages these skills as a portable Agent Plugin. Codex
uses its client-specific manifest; both formats share the same `skills/`
directory.

A consumer links its storage map from `AGENTS.md`. Each entry needs only
purpose, inbox (what and how), and relationships. Resolve maintenance and
lifecycle instructions inside the relevant repository. Local work needs a
brief routing map, not an inventory of other storages' contents.

Existing vault migrations are separate changes: flag conflicting local rules
instead of silently replacing their schemas or moving their notes.

Plugin evaluation: [baseline](evals/baseline.md), [cases](evals/triggers.md),
[results](evals/TESTED.md). Newer skills keep their own evals beside the skill.
