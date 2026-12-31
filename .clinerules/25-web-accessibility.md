# Web accessibility for people and browser agents

Target [WCAG 2.2](https://www.w3.org/TR/WCAG22/) Level AA for affected web experiences.
[Chrome Lighthouse accessibility for agents](https://developer.chrome.com/docs/lighthouse/agentic-browsing/accessibility-for-agents)
explains how named controls and other semantics appear in the browser accessibility tree.

- Design, review or fix content, navigation, controls and tasks for people and browser
  agents with [sos-accessibility](../.agents/skills/sos-accessibility/SKILL.md).
- Check shared UI text, menu destinations and locale fallbacks with [site localization](../.agents/skills/sos-site-localization/SKILL.md).
- Review a page or reader task independently with [sos-accessibility-review](../.agents/skills/sos-accessibility-review/SKILL.md).

## Content and controls

| Surface | Required behavior |
|---|---|
| Structure | Expose landmarks, headings, lists and table headers. Match DOM reading order to visual order. Provide a keyboard path past repeated navigation. |
| Translations | Verify rendered `lang`. Localize accessible names, help and status text on affected translations per [rule 18](18-article-translations.md). |
| Controls | Navigate with links carrying `href`, act with buttons and use native form inputs. Distinguish targets by name or semantic group. |
| Labels | Associate visible labels with fields. Include visible text in computed names. Name icon-only controls by action. Never substitute placeholders or hover-only tooltips. |
| ARIA | Supply names, relationships or states missing from native HTML. Synchronize states such as `aria-expanded` and `aria-invalid` with UI. Expose active controls in the tree. |

Source descriptive links and meaningful image alternatives from content. Follow
[rule 04](04-article-front-matter-and-media.md) and [rule 09](09-hugo-shortcodes-and-partials.md)
for article covers and figure shortcodes. Give decorative template images `alt=""`.
For image-only links, describe the link purpose in the alternative.

## Interaction and feedback

- **Keyboard**. Support every action, logical tab order and exit from each component.
  Keep focus visible. Check for obstruction by sticky controls and overlays.
- **Modals**. Move focus inside on open, keep focus inside while open and return to trigger
  or next logical control on close.
- **Updates**. Expose loading, empty, error and success states where present. Associate
  field errors and recovery steps with inputs. Announce necessary updates through
  status or live regions without moving focus. Preserve client-side update behavior
  and privacy under [rule 16](16-client-side-tools.md).
- **Display**. Apply [rule 21](21-visual-design.md) contrast and focus tokens in both
  light and dark themes. Supplement color cues. Check changed UI for text enlargement
  and narrow-viewport reflow. Confine scrolling to content requiring two-dimensional layout.

## Verification

### Shared layouts

- `layouts/_default/baseof.html` provides the localized skip link and focusable
  `#main-content` target. It owns `<main>` on the homepage, single pages and
  the article, guide and writeup lists. Verify exactly one main landmark on
  sampled pages. Tools, quizzes and search supply their own `<main>` inside
  the focusable content wrapper.
- Test the skip link on page two of a list and on an article URL with a query.
  A `<base>` set to the permalink drops the page number or query when resolving
  `#main-content`. Let page fragments resolve against the document URL.
- Check `layouts/partials/header.html` and fingerprinted `assets/js/site-header.js`.
  Test Tab order, Enter or Space, Escape and focus restoration for More, mobile
  navigation and language selector. Distinguish the localized logo home name from byline links.

### Tasks and evidence

- Follow [rule 27](27-web-quality-and-lighthouse.md) for Lighthouse settings and cross-category evidence.
  Alongside WCAG 2.2, check [WCAG 2.1](https://www.w3.org/TR/WCAG21/) separately where required.
- Complete the rendered task across sampled changed states and affected locales.
  Apply automation, keyboard, screen-reader and accessibility-tree checks as appropriate.
  For agents, locate controls by exposed role and name and verify outcomes.
- Record routes, tools, states, results and skipped checks. Automated scores provide
  partial evidence. Claim WCAG conformance only after evaluating applicable criteria,
  full pages and complete processes.
