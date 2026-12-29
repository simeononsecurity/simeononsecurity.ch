# Clinerules Maintenance — Capture Lessons as You Work

## When to Create or Update a Rule

Update `.clinerules/` as soon as any of these triggers applies. Before the
final commit, check this list again, capture missing lessons and include
the relevant `.clinerules/` files in the same commit.

1. **Mistake or repeatable failure.** Record the failure and fix, including
   rework for wrong colours, formats, file paths or broken commands.
2. **User correction or clarification.** Capture each change in expected behavior.
3. **Non-obvious codebase detail.** Explain conventions you looked up or
   inferred, especially across several files.
4. **New or changed tool, script or pipeline step.** Document behavior and usage,
   including generators, partials, layouts and configuration.
5. **Recurring problem.** Record the shared solution when the same problem recurs across tasks.

## How to Choose the Right File

Find numbered `.clinerules/` files in the generated [Cline rules index](../AGENTS.md#cline-rules).
Start with [rule 22](22-seo-metadata-and-structured-markup.md) for titles,
descriptions, canonicals, hreflang, robots directives or JSON-LD. Use
[rule 27](27-web-quality-and-lighthouse.md) for Lighthouse or cross-category audits.

Revise existing guidance in place under the relevant `##` heading. Merge
duplicates while retaining distinct cases, examples and exceptions. Add
a section for new guidance on the same topic. Only a new topic warrants the
next unused file number and a focused top-level heading. Avoid catch-all files.
Each file answers “What do I need to know to do X correctly on this project?”

## How to Write the Rule

- Name the file, command, field or behavior. Replace “be careful with colours”
  with “The gpt-image-2 model hallucinates pink when the sentinel #FF00FF is
  present. Add an explicit ZERO pink line to the system prompt.”
- End each rule with a check or action, using a checklist, command or example.
- Follow `03-content-writing-style.md`. Use active voice and present tense.
  Cut filler and facts already obvious from the code.

## Shell Text Safety

Double-quoted shell strings execute backtick substitutions. Never use them
to write Markdown or other text containing backticks. Use a single-quoted
heredoc or safely quoted script. Read back the written lines before continuing.

## Agent Bootstrap Files

- `AGENTS.md` is the canonical repository-root bootstrap file.
- `CLAUDE.md`, `CODEX.md`, and `GEMINI.md` point back to `AGENTS.md`.
- `.github/copilot-instructions.md` points to `AGENTS.md` and `.clinerules/`.
- `.cursor/rules/00-project-clinerules.mdc` loads `AGENTS.md` and `.clinerules/` for Cursor.

Keep `./.clinerules/` authoritative. For each new agent integration, add a
small bootstrap pointing to `AGENTS.md` and relevant `.clinerules/` files.
Never duplicate rules in integration directories.

## Conditional Hugo Builds

Use [sos-hugo-validation](../.agents/skills/sos-hugo-validation/SKILL.md)
to choose render scope or inspect output. Full builds take minutes and test
site-wide rendering. Skip them for routine Markdown checks.

**Targeted checks.** Use for one new or edited article, guide, writeup,
course page or reference list, isolated front matter, verified external links,
question banks and generator validation, clinerules or other documentation.
For one page, inspect source and front matter, verify internal and external
links and run relevant scripts or unit tests. Render only the page or section
if useful.

**Hugo build required.** Build for changes affecting shared resources,
page counts or rendering across pages, including the following.

- layouts, templates, partials, shortcodes, theme overrides, shared CSS or JS
- Hugo configuration, output formats, menus, taxonomies, permalinks or languages
- site-wide assets, image processing, cover references or resource pipelines
- XML feeds, sitemaps, robots output, schema, metadata or canonical URL behavior
- new content types or course treatments adding many pages through shared templates
- user-reported rendering problems requiring confirmation in generated HTML

**Full multilingual builds.** Reserve for site-wide changes or release checks.
Run required full builds in the background. Inspect generated output as well as
exit status.

**Release validation.** Resolve the applicable CI workflow's pinned Hugo binary
for permalink lookup and rendering. Log and verify its version in every build log.
If a different binary ran, preserve the failed attempt separately and regenerate
from verified inputs with the pinned binary.

**Isolation.** If a production-config build fails on an unrelated page, isolate
one article before blaming changed content. Copy its bundle into a temporary
content directory. Build with the same language config,
`--contentDir <temporary-content>` and normal `--destination <temporary-output>`.
Inspect the rendered article HTML. Remove a stale `.hugo_build.lock` only after
confirming no Hugo process runs.

When checking permalinks for an isolated render, set `contentDir` in the same
temporary TOML overlay as `resourceDir`. Pass the same config list to
`hugo list all` and the build. Hugo 0.163.3 rejects `--contentDir` on
`hugo list all`.

For translation candidates outside the checkout, run the strict leakage check on
the candidate before copying. Run it again on the in-tree bundle with
`--cover-metadata-base <review-base>`. The Git comparison requires paths inside
the checkout.

In zsh build loops, `status` is a read-only shell parameter. Store command exit codes in a task-specific variable such as `build_rc`.
The `path` array is tied to `PATH`. Use a task-specific name such as `bundle_dir`
for loop values so command lookup stays intact.

## Repository Skills and Routing

- **Ownership.** Numbered rules own policy, schemas and exceptions. Skills own
  workflow and required reading. After rule changes, check dependent skills for
  stale commands or conflicts. Accept equivalents to historical tools if they
  verify the same evidence. Skills never authorize publication, pushes or cache purges.
- **Storage.** Share one copy at `.agents/skills/<name>/SKILL.md`. Point
  tool-specific bootstraps to the generated skill index in `AGENTS.md`.
  Without native discovery, read the selected file directly.
- **Routing.** In each rule, link skills by distinct task and state triggers.
  Every repository skill needs a rule reference. Link companions at the
  applicable skill step or decision. Load only on the stated trigger.
- **Index.** Edit source files for index changes. Use `SKILL.md` front matter
  for names and descriptions and top-level rule headings for titles. After
  inventory or indexed text changes, run `python3 tools/update_agent_index.py`
  with PyYAML from `tools/requirements.txt`. Before finishing, run the CI check,
  `python3 tools/update_agent_index.py --check`.
- **Validation.** Check each skill's front matter and references. Verify every
  routing link after moves or renames. Run new executable helpers on valid and
  failing fixtures and selected real files. Skills and documentation alone
  require no Hugo build.

### External skill references

Register approved external companions in the
[external agent skill catalog](../docs/external-agent-skills.md). Record the
installed name and link directly to the publisher's `SKILL.md` at a full
commit SHA. Link the companion from the repository skill that calls for it.
When an installed copy is unavailable, follow the catalog's fetch procedure
and resolve relative files from the same pinned revision. Review the files
before use. Keep the site's owning workflow and evidence requirements in force.

## Commit Convention

For rule-only changes, prefer this message.

```
docs(clinerules): <short description of what was learned>
```

When updating a rule with a code or content fix, commit both together and
mention the rule in the body, as shown below.

```
fix: <primary change>

- <what was fixed>
- docs(clinerules/07): captured pink-hallucination failure mode and fix
```
