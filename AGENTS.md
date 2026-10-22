# Marketplace instructions

Use the [marketplace guide](README.md) for layout and validation.
Rules for plugin users belong in plugins; marketplace development workflows
belong in this repository. Personal storage paths and policies belong in
consumer repositories. Check `git check-attr guard -- <path>` before edits;
never stamp your own work as reviewed.

## Internal skills

Read these repository-local skills when their task applies. They are not
distributed in the `meta` plugin:

- [editing-this-marketplace](.agents/skills/editing-this-marketplace/SKILL.md):
  adding, changing, validating, or installing this marketplace's plugins.
- [skill-quality](.agents/skills/skill-quality/SKILL.md): deciding whether a
  skill is needed and checking its behavior and triggers.
- [trusting-foreign-skills](.agents/skills/trusting-foreign-skills/SKILL.md):
  reviewing third-party or generated skills and plugin updates used here.

When marketplace work reveals a validated, reusable lesson, find the relevant
existing skill and draft the smallest improvement with a behavioral test.
Use the internal quality and packaging workflows above. Skip uncertain,
one-off, obvious, or unrelated suggestions; omit secrets and personal data.
Leave review stamps unchanged. Consumer corrections are handled by the public
[feedback](plugins/meta/skills/feedback/SKILL.md) skill.

Repository routines live in [maintenance](docs/MAINTENANCE.md); durable planned
work lives in the repo-wide [roadmap](docs/ROADMAP.md).
