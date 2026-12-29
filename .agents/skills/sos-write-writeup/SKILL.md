---
name: sos-write-writeup
description: "Turn supplied CTF, HackTheBox, Sherlock, or challenge-solving material into a SimeonOnSecurity writeup while preserving technical steps and applying the site redaction conventions."
---

## Read first

Read `.clinerules/08-clinerules-maintenance.md`, then rules 12, 03, 04, 05 and 06. Rule 12 governs structure and casual-word exceptions. Inspect a matching crypto or challenge writeup before drafting.

## Workflow

1. Inventory supplied files, commands, findings and final result. Preserve the full solve. Flag missing evidence during drafting. Never invent test runs, security incidents or prompt-injection stories.
2. Follow rule 12's compact first-person format with a provided-files section, walkthrough and result block. Separate commands from output in new code blocks. Avoid formal audit metadata, tool-selection rationales, numbered meta-headings and a Key Takeaways recap.
3. Replace scored answers and identifying values with canonical placeholders. Preserve actual commands and surrounding output. Check for full values and fragments. Never expose secrets or real infrastructure details. Use [OPSEC review](../sos-opsec-review/SKILL.md) for a dedicated publication redaction pass.
4. Verify new source links and local asset references with [article links](../sos-article-links/SKILL.md). Preserve authentic challenge evidence. Use [inline evidence](../sos-inline-evidence/SKILL.md) for supplied screenshots and [content media](../sos-content-media/SKILL.md) for requested covers or illustrations.
5. Compare the final writeup with the supplied solve step by step. Validate front matter, code fences, redaction and targeted rendering under rule 08. Use [accessibility](../sos-accessibility/SKILL.md) for rendered barriers and [web quality](../sos-web-quality/SKILL.md) for shared layout or Lighthouse findings.

## Finish

Report writeup path and verification. Distinguish source findings from commands run during this task. Commit source and media together only when requested.
