# Exam Course "Treatment" Structure

Build or extend Hugo certification courses as complete four-piece treatments.
Follow CompTIA SecOT+ (`SOT-001`) and SecAI+ (`CY0-001`) throughout.

- Create or revise courses, hubs and practice tests with [sos-build-course](../.agents/skills/sos-build-course/SKILL.md).
- Check lesson progression and objective alignment independently with [sos-course-review](../.agents/skills/sos-course-review/SKILL.md).

Reuse one short, lowercase, hyphenated `<exam>` slug across all pieces, e.g. `secot-plus`, `secai-plus`, `cysa-plus`.

## The Four Pieces

1. **Study course**. Create `content/<exam>/<domain-slug>/index.en.md` per official domain.
   Lowercase and hyphenate its title for `<domain-slug>`.
   Use `cover: "/img/cover/comptia-<exam>-<domain-slug>.webp"`.
2. **Start page**. Link every domain and the practice test from `content/<exam>-start/index.en.md`.
3. **Practice test**
   - `content/<exam>-practice-test/_index.en.md` uses front matter only with `layout: "<exam>_quiz"`.
   - Create `layouts/section/<exam>_quiz.html` from a working quiz with `sed` below.
   - Serve `static/quiz-dicts/<examdict>.json` at `https://simeononsecurity.com/quiz-dicts/<examdict>.json`.
4. **Listings**. Add course and test to both pages. Always rewrite each in full with
   `write_to_file`, then verify with `grep -c "<exam>"`. Past `replace_in_file` edits failed silently.
   - `content/practice-tests/index.en.md` needs a table row and `###` entry.
   - `content/courses-and-playbooks/index.en.md` needs course and practice-test list entries.

## Front Matter Conventions

Use TOML-style keys in YAML front matter on every content page.

- `title`, `date` (`2025-01-01` for course pages), `toc: true`, `draft: false`
- `description` with one or two skimmable sentences naming exam code and coverage
- `genre: [...]` and `tags: [...]` arrays with exam name, code and key topics
- `cover`, `coverAlt`, `coverCaption`

Omit the practice-test `_index.en.md` body and add these fields.

```yaml
sitemap:
  priority: 0.3
layout: "<exam>_quiz"
```

## Course Domain Page Skeleton

Order `content/<exam>/<domain-slug>/index.en.md` as follows.

1. Open with a plain link paragraph per [rule 03](03-content-writing-style.md#internal-links).
   - Use `[Click Here to Return To the CompTIA <Exam> Course Page](/<exam>-start/)`.
   - Avoid the legacy heading `#### [Click Here to Return To the CompTIA <Exam> Course Page](/<exam>-start/)`.
2. Bold the introductory paragraph explaining domain weight (%) and significance.
   Italicize one study-priority sentence.
3. Give each major objective group a `##` heading. Mix comparison tables and bullets.
4. Close with `## Next Steps` linking the next sibling domain(s) and start page.

## Start Page Skeleton

Order `content/<exam>-start/index.en.md` as follows.

1. Bold the introductory paragraph naming exam code and audience. Italicize the recommended experience line.
2. Show domain weights in a table (`Domain | Title | Exam Weight`).
3. List question types on the `**Exam details:**` line. Remind readers to confirm specifics with CompTIA online.
4. Under `## Resources`, bullet related courses, practice test, official objectives and career playbook.
5. Give each domain a `## Domain N: Title (X%)` section with a `### [Title](/<exam>/<slug>/)` link and bullet summary.
6. Close with a paragraph linking the test and `/courses-and-playbooks/`.

## Quiz Layout Cloning

Never hand-write the quiz layout. Clone a working one and rename every reference.

```bash
sed -e 's/<srcdict>/<newdict>/g' \
    -e 's/<SrcLabel> Quiz/<NewLabel> Quiz/g' \
    layouts/section/<src>_quiz.html > layouts/section/<exam>_quiz.html
```

Verify with `grep` after cloning.

- The structured data and browser fetch use the same dictionary. General quizzes
  share the `$quizBank` name between `quiz_jsonld.html` and the same-origin `data-bank`.
- gtag `event_category` matches the new label, e.g. `'SecOT+ Quiz'`.
- No source exam references remain.

## Build Notes

- Markdown-only additions need front matter, link, question-bank count and changed-file checks. A full multilingual build is optional.
- For new layouts, shortcodes, shared assets, output behavior or other site-wide rendering changes, run
  `npx hugo --gc --minify -D` (roughly 8+ minutes multilingual).
- `execute_command` times out at 30s. Background long builds and poll the log for `Total in`.
  `nohup npx hugo --gc --minify -D > /tmp/<exam>_build.log 2>&1 &`
- Only production CI activates quiz JavaScript. Expect plain section lists in local previews.
  Check template selection separately as described below.

## Parallel Exam Versions

- Security+ SY0-801 uses `security-plus-sy0-801` for domains, hub and test, with explicit
  `security-plus-sy0-801_quiz` layout. Label both editions in listings. Cross-link new hub and test both ways.
- Preserve SY0-701 course and original General Security+ quiz URLs. The older bank maps to neither edition's objectives.
- On Hugo 0.163.3, pair `type: "section"` with an explicit layout under `layouts/section/`.
  Otherwise Hugo searches the page's content type and risks silent fallback to the generic section.
  Verify the quiz UI in the rendered page using the production configuration.

## Verify Objectives in Multi-Column Outlines

A PDF text extraction may place column headings together or mix bullet groups.
Before assigning a numbered objective to a lesson or an assessment item, check
the official PDF page and the position of the heading and bullet. Compare an
independent extraction to catch omitted or merged bullets. Record the edition,
page and any unclear label. When correcting an objective number in an existing
heading, preserve the section anchor and correct the text of referring links.

## Course Description After an Instructional Expansion

When a course adds a lab, assessment route, or series of worked cases, teach
the new material in the lessons and link to it from the hub. Update the course
title, description and catalog label to describe the new learner outcomes.
Preserve the exam code, URL, heading anchors and previous lesson sections.
Verify that course and practice listings describe their actual coverage.
Mirror new hub links and revised lesson labels across the course's localized
hubs. When a lesson is available in English only, identify its language in the
localized link label and use its English URL. Check the destination fragment
and compare strict translation structure before and after the edit.

## Exam Retirement and Replacement

- Confirm codes, objectives, retirement dates and replacement availability with the vendor.
  Check separate regional or exam-language schedules where published. Label confirmed active, overlapping and retired editions.
- Bind objectives, course pages and banks to each exam code. Label retired resources as legacy study material
  and link verified replacements where available. Label general banks by verified objective coverage.
- When changing the supported edition, develop lesson material and practice for its objectives. Update
  the hub title, description, opening and catalog labels to reflect what readers find. Correct obsolete
  availability and coverage claims in place. For overlapping editions, show which study path applies
  on each exam date. Preserve existing lesson sections and verify rendered links and heading IDs.
- Check hub, test, both listings and inter-edition links. Preserve legacy routes by default.
  For approved URL changes, verify old and replacement paths under [rule 28](28-website-release-verification.md).
