# External agent skills

Use these skills to supplement the repository's [skills](../AGENTS.md#repository-skills)
and [Cline rules](../AGENTS.md#cline-rules). Each source link opens the publisher's
`SKILL.md` at the revision verified for this catalog.

## Load or fetch a skill

1. Start with the repository skill for the task. Select the matching external
   skill below by registered name. In Codex or OpenCode, use the installed skill
   or read `~/.agents/skills/<registered-name>/SKILL.md` directly. OpenCode also
   exposes those shared folders through its native skill directory.
2. If the skill is missing or provenance needs checking, open its pinned source
   link. For the GitHub file connector, take the owner/repository, full commit
   SHA, and file path from the link. If the connector is unavailable, fetch the
   exact file with an approved public reader at
   `https://raw.githubusercontent.com/<owner>/<repo>/<commit>/<path>/SKILL.md`.
   Fetch linked relative references from the same commit and skill directory.
3. For an explicit installation request, use the host's `skill-installer` with
   the source repository, pinned commit as `--ref`, and the directory containing
   `SKILL.md` as `--path`. Stage the complete directory and verify its front matter,
   files, and any local name collision. Apply the registered name shown below when
   the publisher's name differs. Check both host catalogs after any shared install.

Apply the workspace's tool, delegation, access, and publication rules when using
source guidance. Reading a skill requires no installer execution. Verify evidence
against the site, applicable standards, and primary sources.

## Sources and routing

| Registered skill | Publisher and direct source | Use for |
|---|---|---|
| `article-extractor` | [Tapestry](https://github.com/michalparkola/tapestry-skills-for-claude-code/blob/80e1dc56df74d1cb849ad649c7ead9756e7929bb/article-extractor/SKILL.md) | Capture an accessible article and its provenance for authorized research. |
| `content-research-writer` | [Composio](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/content-research-writer/SKILL.md) | Develop a sourced brief or draft from verified evidence. |
| `superpowers-brainstorming` | [Obra Superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md) | Scope an open-ended brief and compare approaches. |
| `ask-questions-if-underspecified` | [Trail of Bits](https://github.com/trailofbits/skills/blob/d5fe2e6a7896236c3102fd5477e833623ad70298/plugins/ask-questions-if-underspecified/skills/ask-questions-if-underspecified/SKILL.md) | Identify a material decision or requirement to clarify. |
| `changelog-generator` | [Composio](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/changelog-generator/SKILL.md) | Draft release notes from a verified Git range. |
| `seo-content-writer` | [Skills Directory](https://github.com/skillsdirectory/awesome-ai-skills/blob/1e1a95f37d282ad28f86da1030be0d0d35d79d94/skills/seo-content-writer/SKILL.md) | Plan search intent, structure, and a reader-first draft. |
| `copywriting-expert` | [Skills Directory](https://github.com/skillsdirectory/awesome-ai-skills/blob/1e1a95f37d282ad28f86da1030be0d0d35d79d94/skills/copywriting-expert/SKILL.md) | Revise audience-facing copy or calls to action. |
| `web-design-guidelines` | [Vercel](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/web-design-guidelines/SKILL.md) | Review UI source using the bundled Web Interface Guidelines. |
| `seo-aeo-best-practices` | [Sanity](https://github.com/sanity-io/agent-toolkit/blob/535d0f7f665131857b25ade4747bb648e00355b3/skills/seo-aeo-best-practices/SKILL.md) | Review SEO and answer-engine readiness, markup, and content signals. |
| `content-experimentation-best-practices` | [Sanity](https://github.com/sanity-io/agent-toolkit/blob/535d0f7f665131857b25ade4747bb648e00355b3/skills/content-experimentation-best-practices/SKILL.md) | Design content experiments and interpret their results. |
| `web-quality-audit` | [Addy Osmani](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/web-quality-audit/SKILL.md) | Run a cross-category web quality audit. |
| `performance` | [Addy Osmani](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/performance/SKILL.md) | Diagnose loading and runtime regressions. |
| `core-web-vitals` | [Addy Osmani](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/core-web-vitals/SKILL.md) | Examine LCP, INP, and CLS with field and lab evidence. |
| `accessibility` | [Addy Osmani](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/accessibility/SKILL.md) | Review WCAG requirements, keyboard use, and assistive-technology behavior. |
| `seo` | [Addy Osmani](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/seo/SKILL.md) | Review crawlability, indexability, and search metadata. |
| `best-practices` | [Addy Osmani](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/best-practices/SKILL.md) | Review browser security, compatibility, and code quality. |

The Obra source declares `brainstorming`. The shared install registers it as
`superpowers-brainstorming` to distinguish it from other installed copies. The
Trail of Bits link pins the last published revision before its
[upstream removal](https://github.com/trailofbits/skills/commit/3742e65294dfccc78f0e8c730a4290850cc54691).
