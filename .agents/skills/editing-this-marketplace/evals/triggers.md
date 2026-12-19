# Trigger tests — editing-this-marketplace

## Must load

- "add a plugin to this marketplace"
- "my edited skill does not show up in Codex"
- "check this Codex plugin before pushing; there is no validate command"
- "rename a marketplace plugin"
- "where does SKILL.md go in this repo?"
- "make every plugin compatible with Agent Plugins 1.0"
- "why does this portable plugin manifest load no skills?"

## Must not load

| phrasing | should load |
|---|---|
| "is this skill useful?" | `skill-quality` |
| "is this third-party plugin safe?" | `trusting-foreign-skills` |
| "write a new Codex skill" | `skill-creator` |
| "create a new Codex plugin" | `plugin-creator` |

## Hook discovery check

Install a fixture whose hook is declared only in `.codex-plugin/plugin.json`
and whose root `plugin.json` declares Agent Plugins 1.0. In Codex 0.177.4,
installation succeeds but `/hooks` omits the handler. Declare the hook under
`extensions.com.openai.hooks` in the root manifest, then reinstall. In a new
session, the handler should appear once and its context should appear in the
first model request after approval.
