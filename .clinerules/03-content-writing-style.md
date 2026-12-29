# Content Writing Style and Skimmable Formatting

Make key terms, comparisons and priorities easy to scan in every course, article,
guide and study page. Follow SecOT+ and SecAI+ domain pages for tone and Markdown layout.

Use [sos-write-article](../.agents/skills/sos-write-article/SKILL.md) for
articles and guides, [sos-build-course](../.agents/skills/sos-build-course/SKILL.md)
for lessons and practice-test explanations, and
[sos-write-writeup](../.agents/skills/sos-write-writeup/SKILL.md) for
writeups based on supplied challenge material.

Use [sos-article-readability](../.agents/skills/sos-article-readability/SKILL.md)
for an independent reader pass and [sos-course-review](../.agents/skills/sos-course-review/SKILL.md)
when the assignment checks instructional progression.
Use [sos-beginner-reader](../.agents/skills/sos-beginner-reader/SKILL.md) for
first-use comprehension, [sos-mid-level-reader](../.agents/skills/sos-mid-level-reader/SKILL.md)
for practitioner use, and [sos-expert-reader](../.agents/skills/sos-expert-reader/SKILL.md)
for technical depth and tradeoffs. Use
[sos-blooms-taxonomy-review](../.agents/skills/sos-blooms-taxonomy-review/SKILL.md)
when the assignment checks cognitive demand and activity fit.

## Voice and Sentence Rules

- Address readers as "you". Use clear, spare, active prose. Teach one necessary idea per sentence.
- Keep sentences direct. Mix short and medium lengths to avoid a list-like rhythm.
- Never use em dashes (`—`). Split the sentence or use a comma. Replace prose semicolons with sentence breaks.
- Prefer plain words. Define terms on first use.

## Bloom's Taxonomy — Writing for the Right Cognitive Level

Bloom's Taxonomy classifies goals as cognitive (knowledge and thinking),
affective (attitudes and values) or psychomotor (physical skills).
Target these six cognitive levels, simplest first.

| Level | Verb examples | What the content should do |
|-------|--------------|----------------------------|
| **Remember** | recall, define, list, name | Define the term clearly on first mention |
| **Understand** | explain, summarize, describe | Explain what it does and why it matters |
| **Apply** | use, execute, implement | Show a concrete command or configuration |
| **Analyze** | compare, differentiate, break down | Use tables to compare alternatives |
| **Evaluate** | judge, justify, critique | State when to use it and when not to |
| **Create** | design, build, produce | Give next steps, templates, or exercises |

- **Certification prep, Remember and Understand**. Define every term precisely.
  Explain each concept in one or two sentences. Compare close terms in a table.
- **Tutorials and guides, Apply and Analyze**. Show exact commands, explain each flag and compare approaches in a table.
- **Playbooks and careers, Evaluate and Create**. State tradeoffs directly. End sections with actionable next steps.

Use one level per section. Definition lists only define, command blocks only demonstrate and comparison tables only compare.

### Expanding Explainers Into Practical Guides

Give each related page a distinct question and a new reader outcome beyond definitions.

- Check scope against existing site coverage.
- Progress from definitions and explanations to a worked action, evidence comparison,
  justified choice and reader-created plan or record.
- Include expected reasoning so readers independently check exercise conclusions.
- Label illustrative examples. Separate expected behavior from observations.
- Tailor exercises and outputs to each topic, e.g. access specification, app inventory,
  hosting plan or diagnostic record. Avoid repeating generic exercises.

Record section-to-level mappings during review. Omit instructional design labels
from headings unless teaching instructional design. After expansion, verify the
400-word visual-break limit, scoped internal links and rendered output.

### Additive Revisions of Existing Articles

For additive requests, compare final and original pages. Preserve every section,
image, code block, example and useful technical point. Correct inaccurate claims
or commands in place and supply missing context. Never silently cut material for brevity.
Exclude editorial selection tools and production automation from reader prose.
Discuss AI when AI is the subject.

## Text Emphasis for Skimmability

Use frequent, deliberate emphasis for navigation. Readers should recover all key
points from bold terms and italic callouts alone.

### Bold — the primary workhorse

Include at least one bold element per paragraph except single-sentence transitions
between sections. When unsure, bold the term. One or two bold phrases help readers
skip explanations. Bold terms or short phrases, never whole sentences in ordinary prose.

Bold each of these.

- **Key term on first mention**. "A **programmable logic controller (PLC)** is a ruggedized
  industrial computer..."
- **Lead-in term of every bullet** in a definition list. "**Modbus** is a simple serial protocol..."
- **Exam weight or percentage** in the intro paragraph. "**Securing AI Systems** is **40%** of..."
- **Inline label** before metadata. "**Exam details:**", "**Prerequisites:**", "**Note:**"
- **Conclusion or recommendation** at the end of a section. "**Use ZFS for all production storage.**"
- **Warning or critical caveat**. "**Do not run this command on a live system.**"
- **File names, commands, and configuration keys** inline in prose. "Edit **`/etc/hosts`** to..."

### Italics — callouts and exceptions

Italicize essential callouts and breaks in a pattern. Require italics for these cases.

- *Study-priority callout* on its own line. "*This domain accounts for 28% of the exam. Prioritize it.*"
- *Exception or outlier* in a group. "*OPC UA is the outlier: it was designed with security in mind.*"
- *Recommendation sentence* after a comparison table. "*For most deployments, choose option A.*"
- *Time-sensitive or version note*. "*This behavior changed in version 4.2.*"

Limit each italic passage to one or two sentences. Longer passages obscure the signal.

### Underline — use sparingly for critical warnings

Reserve underlining for the highest-priority data-loss risks where bold alone falls
short, e.g. irreversible erasure. Limit to one or two instances per page where supported.
Standard Markdown lacks underlining. Never insert raw HTML or `<u>` in Markdown.

Avoid this `<u>` example.

```html
<u>**Warning: this command wipes all data on the target disk.**</u>
```

With `markup.goldmark.renderer.unsafe = true`, raw HTML renders but risks intermittent
downstream `hugo --minify` failures (see `15-hugo-internal-template-overrides-and-relative-urls.md`).
Use a Markdown blockquote callout instead.

```markdown
> **Warning: this command wipes all data on the target disk.**
```

### Combined emphasis — bold + italic

Use `***bold italic***` at most once per section to preserve visual hierarchy.
Reserve for the most important concept when one sentence combines key definition and priority callout.

```markdown
***Never expose the management interface to the public internet.***
```

### Emphasis density targets

| Content type | Minimum emphasis density |
|---|---|
| Certification domain page | At least one bolded term per paragraph and one italic callout per `##` section |
| Tutorial / guide | Bolded term on first mention of every command, flag, and file path |
| Bullet definition list | Every bullet lead-in is bolded, no exceptions |
| Comparison table | First column terms are bolded |
| Warning or critical note | Bold the warning label. Underline only for possible data loss outside Markdown |

### Scannability test for emphasis

After drafting, read only bold and italic text. Add emphasis until readers recover all four.

1. Each section's topic
2. Every key term
3. Every warning or exception
4. The recommended action or conclusion

## Paragraphs

- Use two to four sentences and at most six desktop lines per paragraph.
- Break on topic changes, even mid-section.
- Vary short and medium paragraphs. Leave generous white space for readability.

**Bad (wall of text):**
Active Directory provides centralized authentication and authorization across Windows environments.
It also enables Group Policy, centralized user management, delegation, auditing, software
deployment, password policies, and organizational unit management. These features make it one of
the most important components of enterprise Windows environments because administrators need
centralized management to reduce complexity and improve consistency across systems.

**Better (broken up):**
Active Directory is the backbone of most Windows enterprise environments.

It provides:

- Centralized authentication
- Group Policy
- User management
- Software deployment
- Security policy enforcement

Without it, managing hundreds of computers becomes much harder.

## Tables (for comparisons)

Compare peers across a shared dimension in Markdown tables, e.g. components,
systems, protocols, frameworks, attacks or controls. Default to two-column lookups.

```markdown
| Protocol | Use |
|----------|-----|
| **Modbus** | Simple serial or TCP protocol for industrial devices |
| **DNP3** | SCADA communications in utilities |
```

- Bold first-column terms. Limit the second column to one tight clause.
- Use short headers naming relationships, e.g. Term/Definition, Attack/What the attacker does,
  Framework/What it provides, System/Role.
- Always replace prose comparisons of four or more items with tables.
- Keep two or three columns for mobile. A 20-column table is unreadable.
- When benchmarks need charts and tables, pair each chart with an adjacent Markdown table.
  Match units, workloads, estimates and rounding. Separate projections from measured runs.

## Bullet Lists (for definitions and enumerations)

Define related terms in bullets unless readers need side-by-side comparison.
Lead with the bold term and define in one clause.

```markdown
- A **sensor** measures a physical property and reports it to the control system.
- An **actuator** converts a control signal into physical motion or action.
```

- Use one concept and clause per bullet. Start consistently with verbs or nouns.
- Use bullets for three or more related items, pros/cons, requirements or features.
- Number ordered lists and sequential steps.
- Group long lists under subheadings. Break runs exceeding eight bullets.

**Bad (giant undifferentiated list):**
- VLANs
- Bonding
- Bridges
- ZFS
- LVM
- Ceph
- Firewall
- MFA

**Better (grouped):**

**Networking**
- VLANs
- Bonding
- Bridges

**Storage**
- ZFS
- LVM
- Ceph

## Headings

- Add a `##` every 300 to 500 words. Give each `##` section one major topic.
- Aim for five words or fewer. Make headings clear alone. Prefer "Why This Matters" to "Part 2".
- Ask questions where useful, e.g. "What Is a PLC?" over "PLCs".
- Prefer `##` over `###`. Use `####` only when essential. Split pages needing `#####`.

Good heading examples: `Why This Matters`, `Before You Begin`, `Common Mistakes`,
`Performance Results`, `Security Considerations`, `Next Steps`.

## Code Blocks

- Show code before explaining. Explain only important lines and skip obvious syntax.
- Check credential flags in primary documentation before editing examples.
  BitLocker `manage-bde -unlock D: -password` prompts for a password.
  `-recoverypassword <48-digit-key>` takes the recovery password as an argument.
  Never present the former as a safe prompt for the latter.
- Specify the language on every fenced block: ` ```bash`, ` ```yaml`, ` ```json`, ` ```toml`,
  ` ```python`, ` ```powershell`, ` ```go`, ` ```xml`, ` ```ini`, ` ```text`.
- Split long procedures into short blocks. Introduce each step with one line stating its purpose.
  Explain the code after the block.
- Explain output in a separate block labeled ` ```text`. Never mix commands and expected
  output in the same block.
- For before-and-after diagnostics, use a fresh output directory for each run and a
  distinct filename for each capture. Tell readers to stop when setup or collection
  fails. In a handoff template, list the evidence filename, capture time, source
  processing time when available, and system identity for each report.

```bash
apt update
apt full-upgrade
```

Expected output:

```text
Reading package lists... Done
Building dependency tree... Done
```

- For resumable disk imaging exercises, create the fixture as an ordinary file in a fresh temporary directory.
  Put known nonzero data beyond the first copy boundary. Compare the resumed image byte
  for byte and verify extracted files against original checksums.

## Callout Boxes

Highlight information easy to miss in prose with blockquotes at section ends or
immediately after steps. Never interrupt explanations. Suggested labels follow.

- **Key Takeaway** for a one-sentence section summary
- **Warning** for breakage or data loss
- **Tip** for optional optimizations
- **Best Practice** for recommended approaches
- **Common Mistake** for frequent errors
- **Expected Result** for successful step outcomes

## Article and Tutorial Structure

### Reader-first article standard

For every new or revised article, apply these checks alongside the formatting rules.

1. Pick one main question. Name the reader, goal and useful outcome. Check nearby coverage for a distinct purpose.
2. Write a specific `title` matching subject and answer. Front matter `title` supplies both visible H1 and HTML title.
   Check both when rendering falls within scope.
3. Open with a specific reader scenario. Ask the central question plainly. Answer in the next sentence or short paragraph.
   Promise a concrete result from the same scenario before setup.
4. Organize H2 and H3 headings by reader task. Give each section one purpose. Number procedures and illustrate complex ideas.
5. Give readers enough to act. Add missing decisions and checks. Cut filler and avoid fixed word targets.
   For practical guides, trace a realistic example from initial conditions through decision, action and verification.
   Supply required inputs or settings, a completed artifact or example result and a response to a credible failure.
6. Choose a primary search phrase describing the question. Use the phrase naturally in the title, introduction and a relevant heading where appropriate.
   Include useful related terms only. Never repeat for ranking alone.
7. Verify claims, dates, figures and advice against reliable sources. Cite nearby. Distinguish observations,
   external findings, estimates and recommendations. Add firsthand experience, supported analysis or concrete examples.
   Never imply firsthand testing without direct experience.
8. Link relevant site articles with descriptive anchors and reliable external sources supporting claims.
   Verify destinations under rule 06.
9. Restate takeaways in fresh words and close with a useful next step.
10. Write a unique, concise `description` of the finished article. Check whether the article fulfills every promise in the title, H1 and description.
    Before publishing, reread for accuracy, readability, stale details, broken links and overlap.

**Worked cases**

- Match the reader's operating scale. Cover relevant dependencies, alternate ownership, common variations,
  migration and recovery. If readers need wider rollout planning, embed any simplified pilot in a realistic example.
  Label documented deployments and fictional scenarios separately. Split extra material by decision.
- Follow one scenario from opening problem through final verification. Let results drive each check or branch.
  Close on the original decision, supporting result and completion check. Cite sources beside the decisions
  they explain. Keep simulation inputs, model results and real-device checks distinct throughout.

**Tutorial and guide sequence**

Use every step below for tutorials and guides. For articles, include only sections serving the question.
Omit prerequisites, estimates or troubleshooting from articles when unhelpful.

1. **Short summary**. Explain coverage and significance in two to four sentences.
2. **Key Takeaways**. List learning outcomes in three to five bullets.
3. **Prerequisites**. List starting requirements.
4. **Estimated time and difficulty**. Set expectations for effort.
5. **Table of Contents**. Include above 1,500 words.
6. **Sections**. Use one `##` per major topic. Alternate tables, bullets and prose.
7. **Troubleshooting**. Pair common failures with fixes.
8. **Next Steps**. Direct readers onward.

Apply the "30-second skim test". Add structure until headings, bullets, callouts,
tables and images alone convey purpose, major sections, key conclusions and next action within 30 seconds.

## Front-Loading and Progressive Disclosure

- Open each section with its main point and immediate relevance. Answer "why should I care?" up front.
- Introduce concepts as needed. Follow recommendations immediately with caveats and limitations.
- Read the opening alone. A reviewer should quote question, direct answer and promised result in order.
  Connect successive sentences through one task before prerequisites or background.

**Bad:** "Before discussing snapshots, let's first look at storage architecture..."

**Better:** "VM snapshots save state instantly. Here is how to create one and where they fall
short."

## Sections and Transitions

- Finish every major section with a short bridge to the next topic.
- Add a "Bottom line" or "What you learned" summary after sections longer than 500 words.

Examples of good bridges:
- "Now that storage is configured, the next step is networking."
- "With networking complete, the next section covers security."

## Scannability Checklist

Before publishing articles or course pages, check each item.

- [ ] One topic per `##` section with a `##` every 300 to 500 words
- [ ] At most four sentences per paragraph and ample space between sections
- [ ] Bullets for long prose lists and tables for comparison paragraphs
- [ ] A concrete example after every abstract concept
- [ ] Callouts for important information
- [ ] Headings, bullets and callouts alone explain the article
- [ ] Language labels on all code blocks
- [ ] Opening asks and answers a concrete question and gives a specific reason to continue
- [ ] Worked example shows inputs or decisions, success criteria and failure response
- [ ] Rendered desktop and phone layouts offer frequent visual breaks and diagrams
  for tracing relationships or decisions per [rule 11](11-inline-image-strategy.md).

## Internal Links

Cross-link courses thoroughly.

- Open every domain with a plain paragraph linking back to the start page.
  Navigation headings obscure lesson outlines for readers and search engines.
- Close with `## Next Steps` linking the next sibling domain and start page.
- Link every domain, practice test, related courses and official objectives from the start page.
- Use root-relative internal links (`/secot-plus/ot-risk-management/`). Avoid absolute URLs.
- Link sibling courses and playbooks on first mention ("[CompTIA Security+ Course](/security-plus-start/)").

## Page Rhythm

Alternate domain page formats.

1. Bold the exam-weight introduction. Add one italic priority callout.
2. Frame the topic in two or three sentences.
3. Follow a `##` heading with a table or bullets and an optional one-line italic insight.
4. Repeat for each objective group. Consider varying consecutive tables or consecutive lists for easier scanning.
5. Close with `## Next Steps` and links.

## Breaking Up Walls of Text with Shortcodes

Use shortcodes wherever prose benefits from visual breaks, demonstrations or clear
next actions. See `09-hugo-shortcodes-and-partials.md` for all parameters.

### Embed a relevant video with `{{< youtube >}}`

When a demonstration beats three more paragraphs, embed a video. Embed immediately after the
relevant `##` heading, before prose.

```text
{{< youtube id="USjZcfj8yxE" >}}
```

Use directly relevant videos only. Avoid filler or tangents.

- Follow a multi-step process introduction with an available walkthrough.
- Follow a comparison with a live demonstration clarifying differences.
- End an introduction with a "see it in action" supplement.

### Add a relevant image or diagram with `{{< figure >}}`

Break up text with output screenshots, system diagrams or physical hardware photos.

```text
{{< figure src="cluster-overview.webp" alt="Diagram showing the three-node cluster layout" >}}
```

- Place figures immediately before or after the illustrated sentence. Avoid distant section ends.
- Describe visible details in `alt` text. A name alone falls short.
- Add a one-line `caption` only when needed beyond nearby prose.
- Use bare filenames beside `index.en.md` and full `https://` URLs for external images.
- Always use `{{< figure >}}`. Never use raw `<img>` tags or bare Markdown `![]()`.

### Add a CTA button with `{{< centerbutton >}}` or `{{< button >}}`

Make the next action explicit when readers should buy a product, read a related
guide, download a tool or take a practice test.

```text
{{< centerbutton href="/casp-plus-practice-test/" >}}
  Take the CASP+ Practice Test
{{< /centerbutton >}}
```

```text
{{< button href="https://amzn.to/XXXXX" >}}
  Buy on Amazon
{{< /button >}}
```

- Center standalone CTAs on their own line with `{{< centerbutton >}}`.
- Use `{{< button >}}` inline or in a short link list.
- Place one CTA at section end. Avoid competing actions or interrupted explanations.
- Start with a verb, e.g. "Take the Practice Test", "Read the Guide", "Shop Now".

### When to reach for a shortcode

As a rule, add a shortcode after more than 400 words broken only by headings or bullets
to keep readers engaged.

| Situation | Shortcode to use |
|-----------|-----------------|
| Multi-step process with a video walkthrough available | `{{< youtube >}}` |
| Hardware, software UI screenshot, or system diagram | `{{< figure >}}` |
| End of section with a clear next action | `{{< centerbutton >}}` |
| Inline link that needs to stand out as a button | `{{< button >}}` |

During the post-draft scannability pass, break up every 400-word stretch lacking
a shortcode, heading, table or code block.

## Revising Technical Course Claims

When extending modules, correct unsupported claims across explanations, comparison tables,
exercises and answer keys together. Supplements alone leave contradictions.

- Distinguish **reachability, authentication, and authorization** in network examples.
- Describe **visibility as an observation**, not a universal property of HTTPS, a
  scan type, a process name, or in-process execution.
- Identify **account authority, SID, and process context** before interpreting HKCU
  or a Windows permission result.
- Treat **public availability and collection method** as separate OSINT facts.
- Label proposed lab results as **expected reasoning**, never as measurements made
  during article preparation.

Check the full revised module for lingering contradictions. Verify linked primary
sources and match the answer key against the new explanation.

## Coding Agent Comparison Scope

- Across vendors compare CLI with CLI and GUI with GUI. Compare CLI against GUI only within one organization.
- Name each interface, e.g. Claude Code CLI or GitHub Copilot in VS Code. Distinguish interfaces from models and execution hosts.
- Separate standalone editors from extensions in GUI roundups. Check every table against this scope before publication.

## Conclusions From Partial Benchmarks

- Open personal benchmarks with a recommendation for tested configurations. Support with GPU mappings,
  input-token counts, correctness outcomes and request latency. Omit timestamped recaps,
  outcome-coverage percentages and ledger terminology from openings.
- When asked for a general account of testing, omit calendar dates and clock times from body text.
  Keep publication dates in front matter. Map hardware with neutral system letters and remove private infrastructure identifiers.
- Analyze results. Avoid narrating source artifacts or substituting missing-field lists for analysis.
  Show complete result tables and failed attempts. Limit recommendations to passing routes and workloads.
  Explain limitations only where they change the practical choice.

## Original Articles From Source Material

Research supplied articles, videos, transcripts, reports and notes. Define the reader's
question and outline an independent answer. Check primary sources, reconcile conflicts
and add useful analysis, comparisons, calculations or practical guidance.

- **Structure**. Choose headings and argument order for readers. Avoid tracing a source's
  opening, sequence, examples and conclusion section by section.
- **Expression**. Explain verified facts through your own reasoning. Avoid sentence-by-sentence
  paraphrase and synonym swaps. Quote distinctive wording sparingly with attribution.
- **Contribution**. Add a supported insight, worked example, decision method or explanation.
  Label illustrative examples and assumptions. Never invent tests, observations or evidence.
- **Attribution**. Credit borrowed findings, measurements and distinctive ideas beside claims,
  even after rewriting. Keep source introductions and commentary brief unless asked for
  reviews, critiques, summaries or other source-focused treatments.
- **Media**. Place requested embeds beside supporting material and include a reference entry.
  Skip chapter recaps and source narration unless requested.

Compare the finished outline, examples and wording against main sources. Rework close
structural or verbal imitation. Verify attribution and a complete standalone answer.

## Supplied Videos as Topic Context

Organize standalone articles from contextual videos or transcripts around reader decisions
and tasks. Avoid recap, reaction and fact-check framing in introductions and sections.
Verify technical claims with primary sources. Omit source-video sections and embeds unless
requested. Credit sources briefly beside claims. Check the full article for transcript framing.
