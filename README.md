---
parent: AGENTS.md
---

# AI tools for mathematicians / ИИ-инструменты для математиков

[Русский](#русский) · [English](#english)

## Русский

Это набор (точнее, marketplace) плагинов Codex для чтения математических статей, разбора
доказательств, работы с LaTeX и Typst, библиографией, Lean и исследовательскими
заметками. Устанавливайте только нужные плагины.

### Установка

Достаточно дать своему агенту ссылку на этот репозиторий и попросить установить.

Явные команды установки плагинов для OpenAI-агента `codex`:

```sh
codex plugin marketplace add aperep/my-ai-plugins --ref main
codex plugin add research@aperep
codex plugin list
```

Другие плагины устанавливаются так же: например,
`codex plugin add math-writing@aperep`. После установки начните новую сессию
Codex.

### Использование

- Плагин — устанавливаемая группа навыков; навык — инструкция для определённого
  типа задачи.
- Обычно достаточно описать задачу обычным языком: Codex выбирает подходящий
  навык по контексту.
- При необходимости назовите навык явно: например, «используй
  `research:reason`».
- Навык содержит инструкции и может использовать справочные материалы, шаблоны,
  локальные скрипты или внешние сервисы. Плагин также может добавлять hooks.
  Существенные механизмы перечислены ниже.

### `research`

Чтение и разбор математических текстов, аннотирование и явно запрошенная
формализация.

| Навык | Когда использовать | Что делает |
|---|---|---|
| [`extracting-precise-results`](plugins/research/skills/extracting-precise-results/SKILL.md) | При чтении статьи для обзора литературы или точного цитирования результата | Извлекает номер, гипотезы, заключение и точное место утверждения в источнике |
| [`reason`](plugins/research/skills/reason/SKILL.md) | Когда ищете доказательство или разбираете существующее | Неформально разбирает шаги, предположения, примеры и пробелы по указанному контексту |
| [`interlinear`](plugins/research/skills/interlinear/SKILL.md) | Когда нужен подстрочник с пояснениями, переводом или замечаниями | Размечает предложения LaTeX стабильными `\itag`-метками и хранит типизированные аннотации в отдельном файле |
| [`formalize`](plugins/research/skills/formalize/SKILL.md) | Когда формализуете выбранное утверждение или проверяете доказательство в Lean | Готовит Lean-код, запускает проверку, фиксирует toolchain и отделяет сгенерированное от проверенного |

Встроено: LaTeX-пакет `interlinear.sty`, схема аннотаций и режимы отображения.
`formalize` использует локальный Lean и закреплённые зависимости проекта.
Он сверяет точный тип утверждения и проверяет, от каких аксиом зависит доказательство.

### `math-writing`

Подготовка и языковая правка математических текстов.

| Навык | Когда использовать | Что делает |
|---|---|---|
| [`proofreading-pass`](plugins/math-writing/skills/proofreading-pass/SKILL.md) | При вычитке LaTeX-статьи перед отправкой соавторам или в журнал | Исправляет однозначные языковые и LaTeX-ошибки; готовит исправленный исходник, журнал и `latexdiff` |
| [`simple-english`](plugins/math-writing/skills/simple-english/SKILL.md) | Когда хотите упростить английский текст | Переписывает его прямым языком, сохраняя смысл и авторский голос |
| [`occam-no-slop`](plugins/math-writing/skills/occam-no-slop/SKILL.md) | Когда сокращаете математический текст и убираете словесный наполнитель | Убирает лишнюю риторику, повторы и разбиения на случаи, сохраняя утверждения |
| [`project-scaffold`](plugins/math-writing/skills/project-scaffold/SKILL.md) | Когда начинаете новую статью или обновляете преамбулу существующей | Подбирает LaTeX- или Typst-каркас, обозначения и окружения; сравнивает с существующими файлами перед изменением |
| [`russian-translation`](plugins/math-writing/skills/russian-translation/SKILL.md) | Когда переводите, пишете или редактируете математический текст по-русски | Применяет русскую математическую терминологию и стиль автора плагина, сохраняя смысл и LaTeX |
| [`speech-style-adaptation`](plugins/math-writing/skills/speech-style-adaptation/SKILL.md) | Когда хотите написать или переработать английский текст в стиле автора плагина | Применяет правила авторского стиля из корпуса: лексику, ритм и логические переходы |

Встроено: LaTeX- и Typst-каркасы, окружения, обозначения, `latexmk`/`latexdiff` workflow,
терминология и два авторских корпуса. `project-scaffold` содержит заглушки для
контактов; оба voice-навыка настроены на стиль автора плагина.
Typst-каркас содержит все обозначения из LaTeX, русские и английские окружения
и использует нативные формулы, ссылки и библиографию Typst.
Для компиляции LaTeX нужны TeX-дистрибутив и `latexmk`; для `proofreading-pass` —
также `latexdiff`. Для Typst-каркаса нужен Typst. Плагин их не устанавливает.

### `biblio`

Проверка библиографии и синхронизация библиографических записей.

| Навык | Когда использовать | Что делает |
|---|---|---|
| [`bibliography-check`](plugins/biblio/skills/bibliography-check/SKILL.md) | При проверке списка литературы или отдельной библиографической записи | Сверяет авторов, название, год, страницы и DOI с Semantic Scholar и MathNet |
| [`zotero-library`](plugins/biblio/skills/zotero-library/SKILL.md) | Когда ищете, добавляете или обновляете записи в Zotero | Проверяет метаданные, ищет дубликаты, сохраняет ключи цитирования и синхронизирует локальные записи |
| [`mathscinet`](plugins/biblio/skills/mathscinet/SKILL.md) | Когда нужен MR-номер статьи | Ищет совпадение в MathSciNet через указанный прокси; сообщает, если получить номер не удалось |
| [`personal-bibliography`](plugins/biblio/skills/personal-bibliography/SKILL.md) | Когда готовите список работ автора плагина или используете его библиографию | Выбирает или обновляет записи во встроенных TeX-корпусах, сохраняя ключи цитирования |

Встроено: Python-парсер `\bibitem`, web-запросы к Semantic Scholar и MathNet,
правила citation keys и персональные TeX-корпуса. `zotero-library` требует
доступного Zotero connector. `mathscinet` требует частной конфигурации доступа
и сети вашего учреждения или VPN; значения credentials в плагин не входят.
Для локального парсера нужен Python 3; для поиска MR — также `curl`.
Доступ к MathSciNet задаётся переменными `MATHSCINET_PROXY`,
`MATHSCINET_PROXY_USER` и `MATHSCINET_PROXY_PASS`.

### `typst`

Нативное написание Typst-документов и перенос из LaTeX.

| Навык | Когда использовать | Что делает |
|---|---|---|
| [`typst`](plugins/typst/skills/typst/SKILL.md) | Когда пишете статью или слайды в Typst, переносите LaTeX либо проверяете `.typ` | Применяет нативный синтаксис Typst, использует шаблоны и проверяет остаточные LaTeX-конструкции |

Встроено: таблица LaTeX → Typst, шаблоны русской заметки и слайдов и локальный
`check_typst_migration.py`. Для компиляции нужен Typst; шаблоны содержат
заглушки для автора, даты, учреждения и логотипа, которые следует заменить.

### `knowledge`

Поиск и обслуживание исследовательских заметок и связанных хранилищ.
[Подробное описание плагина](plugins/knowledge/README.md).

| Навык | Когда использовать | Что делает |
|---|---|---|
| [`find`](plugins/knowledge/skills/find/SKILL.md) | Когда ищете записанную идею, решение или разговор и не помните точное место | Ищет по карте связанных хранилищ и возвращает найденные источники |
| [`knowledge-rule`](plugins/knowledge/skills/knowledge-rule/SKILL.md) | Когда сохраняете материал, выбираете для него место или делитесь им без переноса | Выбирает каноническое место, сохраняет происхождение и проверяет аудиторию при передаче |
| [`move`](plugins/knowledge/skills/move/SKILL.md) | Когда переносите заметки или другие объекты на новое постоянное место | Переносит объекты и вложения, удаляет исходники после проверки результата и обновляет известные ссылки |
| [`process-inbox`](plugins/knowledge/skills/process-inbox/SKILL.md) | Когда разбираете накопившийся inbox или серию материалов | Классифицирует материалы и обрабатывает их по правилам конкретного хранилища |
| [`audit-knowledge`](plugins/knowledge/skills/audit-knowledge/SKILL.md) | При плановой проверке базы заметок | Ищет дубликаты, сироты, битые ссылки и устаревшие сведения; предлагает исправления |
| [`agent-charter`](plugins/knowledge/skills/agent-charter/SKILL.md) | Когда задаёте или меняете назначение, правила и личность прикреплённого к репозиторию агента | Ведёт `docs/charter`, сравнивает его с рабочими инструкциями и сообщает точные самоизменения агента |

Встроено: правила размещения, переноса и проверки заметок. Карту хранилищ и
локальные правила задайте в своём репозитории и свяжите с `AGENTS.md`.
Подключения к внешним хранилищам настраиваются отдельно; плагин их не включает.
Для агентской документации и обслуживания репозитория используйте вместе с
`meta`; без него навыки опираются на доступные локальные инструкции.

### `dev`

Разработка программного обеспечения, в том числе математического.

| Навык | Когда использовать | Что делает |
|---|---|---|
| [`flow`](plugins/dev/skills/flow/SKILL.md) | Когда поручаете агенту разработку или завершение изменения кода | Ведёт задачу через нужные стадии: требования, реализацию, проверки и согласованную работу с Git |
| [`grill-docs`](plugins/dev/skills/grill-docs/SKILL.md) | Перед реализацией новой функции, когда нужно согласовать требования | Задаёт существенные вопросы и описывает границы, поведение и критерии приёмки |
| [`debug`](plugins/dev/skills/debug/SKILL.md) | Когда программа работает неверно или падает тест | Воспроизводит сбой, находит причину и, если запрошено исправление, меняет код и проверяет результат |
| [`tdd`](plugins/dev/skills/tdd/SKILL.md) | Когда добавляете поведение, исправляете известную ошибку или делаете рефакторинг | Подбирает содержательные тесты, пишет их до реализации, где это применимо, и проверяет изменение |
| [`verify`](plugins/dev/skills/verify/SKILL.md) | Перед тем как считать изменение готовым | Запускает относящиеся к задаче проверки, фиксирует результаты и недостающие подтверждения |
| [`review`](plugins/dev/skills/review/SKILL.md) | Когда нужен разбор конкретного diff или подготовленного коммита | Проверяет корректность и/или сложность изменений и указывает конкретные проблемы с их расположением |
| [`audit`](plugins/dev/skills/audit/SKILL.md) | Когда хотите упростить весь репозиторий | Ранжирует лишние зависимости, абстракции и код, который можно удалить или заменить стандартными средствами |

Встроено: инструкции и общий Occam-reference. Плагин использует Git, тесты и
инструменты самого проекта; отдельного сервиса или фонового процесса нет.

### `meta`

`meta` задаёт общие принципы работы агента в любом репозитории и
метапринципы: как вести, обновлять и проверять собственные инструкции агента.

На практике это навигация по агентской документации, обслуживание по местному
регламенту, отслеживание изменений в проверенных человеком инструкциях и
обратная связь владельцу плагина в виде теста. `meta` применим в том числе к
хранилищам `knowledge`, но не подменяет их предметные правила и не вводит
единую структуру для всех репозиториев.

| Навык | Когда использовать | Что делает |
|---|---|---|
| [`doc-map`](plugins/meta/skills/doc-map/SKILL.md) | При создании или перестройке документации для агента в любом репозитории | Строит и проверяет карту от `AGENTS.md`: поля `parent`, ссылки и размещение документов; отделяет документацию от содержимого репозитория |
| [`maintenance`](plugins/meta/skills/maintenance/SKILL.md) | Когда запускаете плановое обслуживание репозитория или проверяете изменения после человеческой ревизии | Выполняет локальный регламент, разбирает inbox, ведёт roadmap и сообщает об изменениях в файлах с review guard, не меняя отметки проверки |
| [`feedback`](plugins/meta/skills/feedback/SKILL.md) | Когда пользователь корректирует результат работы навыка плагина или просит подготовить обратную связь | С согласия пользователя оформляет тест для владельца: через PR или текст для копирования; называет тест red test только после подтверждённого падения |

Встроено: Python-проверка карты документов и eval-файлы. Правила `AGENTS.md` и
`guard=human-revised` в `.gitattributes` задают границу человеческой проверки:
это учёт ревизий, а не запрет на редактирование и не hook.
При настройке `meta` загрузите [принципы работы](plugins/meta/PRINCIPLES.md)
через хук `SessionStart`. В Codex он входит в плагин и также добавляет правила
карты и ограниченный индекс документации. Если хук недоступен, скопируйте весь
блок принципов в `AGENTS.md` рабочего репозитория.
Для скриптов нужен Python 3. Codex запускает hooks только после того, как
пользователь проверит их определения и разрешит выполнение.

Плагин `obsidian` зарезервирован и сейчас недоступен для установки.

## English

This is a Codex plugin marketplace for reading mathematical papers, analysing
proofs, working with LaTeX and Typst, maintaining bibliographies, using Lean,
and managing research notes. Install only the plugins you need.

### Installation

Give your agent a link to this repository and ask it to install the plugins.

Explicit installation commands for OpenAI's `codex` agent:

```sh
codex plugin marketplace add aperep/my-ai-plugins --ref main
codex plugin add research@aperep
codex plugin list
```

Install other plugins in the same way, for example
`codex plugin add math-writing@aperep`. Start a new Codex session after
installation.

### Usage

- A plugin is an installable group of skills; a skill is an instruction set for
  a particular task shape.
- Usually, describe the task normally and Codex selects the relevant skill from
  context.
- Name a skill explicitly when needed, for example: “use `research:reason`.”
- A skill contains instructions and may use references, templates, local
  scripts, or external services. A plugin may also add hooks. Material
  mechanisms are listed below.

### `research`

Reading and analysing mathematical texts, annotation, and explicitly requested
formalisation.

| Skill | When to use it | What it does |
|---|---|---|
| [`extracting-precise-results`](plugins/research/skills/extracting-precise-results/SKILL.md) | When reading a paper for a literature survey or citing a specific result | Extracts the statement's number, hypotheses, conclusion, and exact source location |
| [`reason`](plugins/research/skills/reason/SKILL.md) | When working out a proof or examining an existing one | Analyses steps, assumptions, examples, and gaps informally using the specified context |
| [`interlinear`](plugins/research/skills/interlinear/SKILL.md) | When adding sentence-level explanations, translations, or comments to a text | Labels LaTeX sentences with stable `\itag` IDs and stores typed annotations in a separate file |
| [`formalize`](plugins/research/skills/formalize/SKILL.md) | When formalising a selected statement or checking a proof in Lean | Prepares Lean code, runs checks, records the toolchain, and distinguishes generated code from checked proofs |

Bundled mechanisms: the `interlinear.sty` LaTeX package, annotation schema, and
rendering modes. `formalize` uses local Lean and the project's pinned
dependencies, checking the exact statement type and its axiom dependencies.

### `math-writing`

Preparing and editing mathematical prose.

| Skill | When to use it | What it does |
|---|---|---|
| [`proofreading-pass`](plugins/math-writing/skills/proofreading-pass/SKILL.md) | When copyediting a LaTeX paper before sharing it with coauthors or submitting it | Applies unambiguous language and LaTeX fixes; produces a corrected source, change log, and `latexdiff` |
| [`simple-english`](plugins/math-writing/skills/simple-english/SKILL.md) | When simplifying English prose | Rewrites it in direct language while preserving meaning and authorial voice |
| [`occam-no-slop`](plugins/math-writing/skills/occam-no-slop/SKILL.md) | When tightening mathematical prose and removing filler | Cuts unnecessary rhetoric, repetition, and case splits while preserving the claims |
| [`project-scaffold`](plugins/math-writing/skills/project-scaffold/SKILL.md) | When starting a new paper or refreshing an existing preamble | Selects a LaTeX or Typst scaffold, notation, and environments; compares existing files before changing them |
| [`russian-translation`](plugins/math-writing/skills/russian-translation/SKILL.md) | When translating, drafting, or revising mathematical prose in Russian | Applies Russian mathematical terminology and the plugin author's style while preserving meaning and LaTeX |
| [`speech-style-adaptation`](plugins/math-writing/skills/speech-style-adaptation/SKILL.md) | When drafting or revising English prose in the plugin author's style | Applies corpus-based voice rules for word choice, rhythm, and logical transitions |

Bundled mechanisms: LaTeX and Typst scaffolds, environments, notation,
`latexmk`/`latexdiff` workflow, terminology, and two authorial corpora.
`project-scaffold` contains contact placeholders; both voice skills are
calibrated to the plugin author's style. The Typst scaffold includes every LaTeX
notation macro and both theorem languages, using native Typst math,
references, and bibliography.
LaTeX compilation requires a TeX distribution and `latexmk`; `proofreading-pass`
also requires `latexdiff`. The Typst scaffold requires Typst. The plugin does
not install them.

### `biblio`

Bibliography verification and record synchronisation.

| Skill | When to use it | What it does |
|---|---|---|
| [`bibliography-check`](plugins/biblio/skills/bibliography-check/SKILL.md) | When checking a bibliography or an individual citation | Verifies authors, title, year, pages, and DOI against Semantic Scholar and MathNet |
| [`zotero-library`](plugins/biblio/skills/zotero-library/SKILL.md) | When finding, adding, or updating Zotero records | Verifies metadata, checks for duplicates, preserves citation keys, and synchronises local records |
| [`mathscinet`](plugins/biblio/skills/mathscinet/SKILL.md) | When you need a paper's MR number | Looks for a matching MathSciNet record through the specified proxy and reports unsuccessful lookups |
| [`personal-bibliography`](plugins/biblio/skills/personal-bibliography/SKILL.md) | When preparing the plugin author's publication list or using their bibliography | Selects or maintains entries in the bundled TeX corpora while preserving citation keys |

Bundled mechanisms: a local `\bibitem` parser, web requests to Semantic Scholar
and MathNet, citation-key rules, and personal TeX corpora. `zotero-library`
requires an available Zotero connector. `mathscinet` requires private access
configuration and your institution's network or VPN; credentials are not bundled.
The local parser requires Python 3; MR lookup also requires `curl`.
Configure MathSciNet access through `MATHSCINET_PROXY`,
`MATHSCINET_PROXY_USER`, and `MATHSCINET_PROXY_PASS`.

### `typst`

Native Typst authoring and LaTeX migration.

| Skill | When to use it | What it does |
|---|---|---|
| [`typst`](plugins/typst/skills/typst/SKILL.md) | When writing a paper or slides in Typst, migrating LaTeX, or reviewing a `.typ` file | Applies native Typst syntax, uses bundled templates, and checks for leftover LaTeX constructs |

Bundled mechanisms: a LaTeX-to-Typst map, Russian note and slide templates, and
the local `check_typst_migration.py` checker. Typst is required for compilation;
the templates contain author, date, institution, and logo placeholders to replace.

### `knowledge`

Finding and maintaining research notes and related stores.
[Detailed plugin documentation](plugins/knowledge/README.md).

| Skill | When to use it | What it does |
|---|---|---|
| [`find`](plugins/knowledge/skills/find/SKILL.md) | When looking for a recorded idea, decision, or conversation without remembering its location | Searches the map of linked stores and returns the matching sources |
| [`knowledge-rule`](plugins/knowledge/skills/knowledge-rule/SKILL.md) | When capturing material, choosing where it belongs, or sharing it without relocation | Selects a canonical home, preserves provenance, and checks the audience when sharing |
| [`move`](plugins/knowledge/skills/move/SKILL.md) | When relocating notes or other objects to a new canonical home | Transfers objects and attachments, verifies the result, removes the originals, and updates known links |
| [`process-inbox`](plugins/knowledge/skills/process-inbox/SKILL.md) | When processing an accumulated inbox or a series of materials | Classifies the material and processes it under the store's own lifecycle |
| [`audit-knowledge`](plugins/knowledge/skills/audit-knowledge/SKILL.md) | When carrying out a periodic review of a knowledge store | Finds duplicates, orphans, broken links, and stale information; proposes corrections |
| [`agent-charter`](plugins/knowledge/skills/agent-charter/SKILL.md) | When defining or changing an attached agent's purpose, rules, or personality | Maintains `docs/charter`, compares it with runtime instructions, and reports the agent's exact self-changes |

Bundled mechanisms: rules for placing, moving, and auditing notes. Define the
storage map and local rules in your own repository and link them from
`AGENTS.md`. Configure external storage connections separately; none are bundled.
Use with `meta` for agent-facing documentation and repository maintenance;
without it, the skills use available local instructions.

### `dev`

Software development, including mathematical software.

| Skill | When to use it | What it does |
|---|---|---|
| [`flow`](plugins/dev/skills/flow/SKILL.md) | When assigning an agent a code change or asking it to finish one | Routes the task through requirements, implementation, verification, and the agreed Git workflow |
| [`grill-docs`](plugins/dev/skills/grill-docs/SKILL.md) | Before implementing a feature, when its requirements need clarification | Asks material questions and defines scope, behaviour, and acceptance criteria |
| [`debug`](plugins/dev/skills/debug/SKILL.md) | When a program misbehaves or a test fails | Reproduces the failure, traces its cause, and, when a fix is requested, changes the code and verifies the result |
| [`tdd`](plugins/dev/skills/tdd/SKILL.md) | When adding behaviour, fixing a known bug, or refactoring | Chooses meaningful tests, writes them before implementation where practical, and checks the change |
| [`verify`](plugins/dev/skills/verify/SKILL.md) | Before declaring a change complete | Runs relevant checks and records their results and any missing evidence |
| [`review`](plugins/dev/skills/review/SKILL.md) | When reviewing a specific diff or a prepared commit | Checks correctness and/or complexity and reports concrete issues with their locations |
| [`audit`](plugins/dev/skills/audit/SKILL.md) | When simplifying an entire repository | Ranks dependencies, abstractions, and code that can be removed or replaced with standard facilities |

Bundled mechanisms: instructions and a shared Occam reference. The plugin uses
Git, tests, and tools from the target project; it has no separate service or
background process.

### `meta`

`meta` defines general principles for how an agent works in any repository
and meta-principles for how it maintains, updates, and checks its own
instructions.

In practice, this means navigating agent-facing documentation, following local
maintenance procedures, tracking changes to human-reviewed instructions, and
turning plugin feedback into tests for its owner. `meta` also applies to
`knowledge` stores, but it does not replace their domain rules or impose a single
structure on all repositories.

| Skill | When to use it | What it does |
|---|---|---|
| [`doc-map`](plugins/meta/skills/doc-map/SKILL.md) | When creating or reorganising agent-facing documentation in any repository | Builds and checks the map rooted at `AGENTS.md`: `parent` fields, links, and document placement; separates documentation from repository content |
| [`maintenance`](plugins/meta/skills/maintenance/SKILL.md) | When running routine repository maintenance or checking changes since human review | Follows the local checklist, processes the inbox, maintains the roadmap, and reports changes to review-guarded files without changing review stamps |
| [`feedback`](plugins/meta/skills/feedback/SKILL.md) | When a user corrects work performed with a plugin skill or requests plugin feedback | With consent, prepares a test for the owner through a PR or copyable text; calls it a red test only after observing failure |

Bundled mechanisms: a Python documentation-map checker and evaluation files.
Rules in `AGENTS.md` and `guard=human-revised` in `.gitattributes` define the
human-review boundary: revision tracking, not an editing lock or a hook.
When setting up `meta`, load the [working principles](plugins/meta/PRINCIPLES.md)
through a `SessionStart` hook. The bundled Codex hook also adds map conventions
and a bounded index of the repository's documentation. If the hook is
unavailable, copy the full principles block into the target repository's
`AGENTS.md`.
The scripts require Python 3. Codex runs hooks only after the user reviews
and trusts their definitions.

The `obsidian` plugin is reserved and currently unavailable for installation.

## Свой стиль / Your own writing style

В своей копии плагина замените образцы статей и заново выведите из них правила
стиля. Одной замены корпуса недостаточно: при каждой задаче агент читает
`voice.md`, а к статьям обращается только при необходимости.

In your copy of the plugin, replace the sample papers and derive new voice
rules from them. Replacing the corpus alone is not enough: the agent reads
`voice.md` for every task and consults the papers only when needed.

| Навык / Skill | Образец / Sample paper | Правила / Voice rules |
|---|---|---|
| `speech-style-adaptation` | [jems4.tex](plugins/math-writing/skills/speech-style-adaptation/references/corpus/jems4.tex) | [voice.md](plugins/math-writing/skills/speech-style-adaptation/references/voice.md) |
| `russian-translation` | [P18_ru.tex](plugins/math-writing/skills/russian-translation/references/corpus/P18_ru.tex) | [voice.md](plugins/math-writing/skills/russian-translation/references/voice.md) |

Также пересмотрите правила [введений](plugins/math-writing/skills/speech-style-adaptation/references/introductions.md),
[терминологию](plugins/math-writing/skills/russian-translation/references/terminology.md),
LaTeX-соглашения ([EN](plugins/math-writing/skills/speech-style-adaptation/references/latex.md),
[RU](plugins/math-writing/skills/russian-translation/references/latex.md)) и
[сведения об авторе](plugins/math-writing/skills/russian-translation/references/metadata.md).
В обоих `SKILL.md` обновите имя автора и ссылки на заменённые корпуса.

Also review the [introduction rules](plugins/math-writing/skills/speech-style-adaptation/references/introductions.md),
[terminology](plugins/math-writing/skills/russian-translation/references/terminology.md),
LaTeX conventions ([EN](plugins/math-writing/skills/speech-style-adaptation/references/latex.md),
[RU](plugins/math-writing/skills/russian-translation/references/latex.md)), and
[author metadata](plugins/math-writing/skills/russian-translation/references/metadata.md).
Update the author's name and corpus links in both `SKILL.md` files.

## Compatibility / Совместимость

Codex — основной клиент. У каждого плагина есть также манифест Agent Plugins
1.0; установка в других клиентах зависит от клиента. Подробнее:
[совместимость форматов](docs/DUAL.md) и
[настройка рабочего репозитория](docs/consumer-snippets.md).

Codex is the primary client. Each plugin also has an Agent Plugins 1.0 manifest;
installation in other clients is client-specific. See
[packaging compatibility](docs/DUAL.md) and
[consumer setup](docs/consumer-snippets.md).

## Development / Разработка

Внутренние навыки разработки лежат в `.agents/skills/` и подключаются через
[`AGENTS.md`](AGENTS.md); пользователям плагинов они не поставляются.
Структура marketplace и порядок проверок описаны в
[`editing-this-marketplace`](.agents/skills/editing-this-marketplace/SKILL.md).
При изменении плагина проверяйте оба манифеста, изменённые навыки и локальную
установку в Codex.

Internal development skills live in `.agents/skills/` and are routed through
[`AGENTS.md`](AGENTS.md); they are not distributed with the plugins.
Marketplace layout and validation rules are documented in
[`editing-this-marketplace`](.agents/skills/editing-this-marketplace/SKILL.md).
When changing a plugin, validate both manifests, the changed skills, and a
local Codex installation.

## License / Лицензия

Оригинальные инструкции, код, документация и шаблоны — под [MIT](LICENSE).
Встроенные корпуса статей, библиографии, исходные примеры и сторонние материалы
исключены из этого разрешения; точные пути и сохранённые лицензии — в
[NOTICE](NOTICE).

Original instructions, code, documentation, and templates are licensed under
[MIT](LICENSE). Bundled paper corpora, bibliographies, source examples, and
third-party material are excluded from this grant; see [NOTICE](NOTICE) for
the exact paths and retained licenses.
