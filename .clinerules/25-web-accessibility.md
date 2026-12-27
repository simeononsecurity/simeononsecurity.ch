# Web accessibility for people and browser agents

Use [sos-accessibility](../.agents/skills/sos-accessibility/SKILL.md) when designing, reviewing, or fixing the site's content, navigation, controls, or task flows for people or browser agents. Use WCAG 2.2 Level AA as the target for the affected web experience. Chrome's agent guidance covers how named controls and other semantics surface in the browser accessibility tree. [WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [Chrome Lighthouse accessibility for agents](https://developer.chrome.com/docs/lighthouse/agentic-browsing/accessibility-for-agents)

Use [site localization](../.agents/skills/sos-site-localization/SKILL.md) for
shared interface text, menu destinations, and locale fallback checks.
Use [sos-accessibility-review](../.agents/skills/sos-accessibility-review/SKILL.md)
for an independent review of a specific page or reader task.

## Content and controls

- Use landmarks, headings, lists, and table headers to expose the page structure. Keep the DOM reading order aligned with the visual order. Provide a keyboard path past repeated navigation. Check the rendered `lang` and localize accessible names, help, and status text on affected translated pages. Follow [rule 18](18-article-translations.md).
- Use links with `href` for navigation, buttons for actions, and native inputs for forms. Associate visible labels with fields. Give icon-only controls a name describing the action. Keep visible label text in the computed name. Use distinct names or semantic grouping for controls with different targets.
- Use ARIA where native HTML does not express a needed name, relationship, or state. Keep states such as `aria-expanded` and `aria-invalid` synchronized with the interface. Keep active controls exposed in the tree. Placeholders and hover-only tooltips do not serve as field labels.
- Use descriptive link text and meaningful image alternatives from the content source. Follow [rule 04](04-article-front-matter-and-media.md) and [rule 09](09-hugo-shortcodes-and-partials.md) for article covers and figure shortcodes. Give purely decorative template images `alt=""`. If an image alone labels a link, its alternative describes the link's purpose.

## Interaction and feedback

- Keep actions keyboard operable. Preserve visible focus, logical tab order, and a way to leave each component. Check for obscured focus around sticky controls and overlays. For modal dialogs, move focus inside on open, keep focus within the modal while open, and return focus to the trigger or next logical control on close.
- Expose loading, empty, error, and success states where present. Associate field errors and recovery instructions with their inputs. Use an appropriate status or live region for updates visitors need announced without moving focus. For client-side tools, preserve the update behavior and privacy requirements in [rule 16](16-client-side-tools.md).
- Follow [rule 21](21-visual-design.md) for contrast and focus tokens in light and dark themes. Convey meaning beyond color. Check text enlargement and narrow-viewport reflow for changed UI, with scrolling contained to content that needs a two-dimensional layout.

## Verification

- The homepage main landmark belongs to `layouts/_default/baseof.html`. Keep
  the skip link and its focusable target in sync. Before sharing this wrapper
  with other page kinds, check tool and quiz layouts that already own a
  `<main>`.
- The site header uses `layouts/partials/header.html` and the fingerprinted
  `assets/js/site-header.js`. Check Tab order, Enter or Space, Escape, and
  focus restoration for More, mobile navigation, and the language selector.
  Keep the logo's localized home name distinct from author byline links.

- Follow [rule 27](27-web-quality-and-lighthouse.md) for Lighthouse run settings and cross-category audit evidence. Check [WCAG 2.1](https://www.w3.org/TR/WCAG21/) separately when an applicable requirement names that version.
- Verify the rendered interface and complete the affected task. Use automated checks, keyboard and screen-reader checks, and accessibility-tree inspection as applicable. For agent-facing validation, find controls by exposed role and name, then verify the task outcome. Include changed interactive states and affected locales in the sample.
- Record the routes, tools, states, and results checked. Treat automated scores as partial evidence. Document skipped checks and reserve WCAG conformance claims for evaluations covering the applicable criteria, full pages, and complete processes.
