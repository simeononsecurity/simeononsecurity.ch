# Writeups Format — CTF, Sherlock, and Challenge Write-Ups

Apply this format throughout `content/writeups/`. Cover one challenge, box
or exercise from HackTheBox Machines, Challenges, Sherlocks or another CTF
platform. Follow site prose rule `03-content-writing-style.md`.

- [sos-write-writeup](../.agents/skills/sos-write-writeup/SKILL.md) covers supplied challenge material and existing writeup revisions.
- [sos-opsec-review](../.agents/skills/sos-opsec-review/SKILL.md) covers publication redactions in walkthroughs, media and downloads.

Explain how you solved the challenge in a casual first-person voice. Match `hackthebox-challenges-crypto-*`
and `hackthebox-invite-challenge` with short paragraphs and plain sentences
("I ran...", "you'll get..."). Avoid incident reports and audit logs.

## The Skeleton

1. **Article front matter.** Include `title`, `date`, `draft`, `toc`,
   `description`, `tags`, `cover`, `coverAlt` and `coverCaption`.
2. **Intro.** In one short paragraph of two to four sentences, name the
   platform, challenge and starting material. Optionally paraphrase a short
   official scenario as you would for a friend. Never blockquote the blurb
   verbatim like a disclaimer.
3. **`## Provided Files:`** List exactly what you received (files, ciphertext,
   zip archive or other input).
4. **`## Walk Through:`** Describe each step. Reserve `###` headings for distinct
   phases such as password cracking, triage and disassembly. A short crypto
   challenge needs no `###` subheadings. One paragraph per step works.
5. **Result.** Close with a flag or result block such as `### Flag Example:`.
   Apply the redaction rules below.

Keep this structure. Omit metadata blockquotes, metadata tables, purpose sections
such as “What Is This?” or “Why This Write-Up Exists” and numbered structures
such as `## 1.` / `## 2.` top-level headings.

## How to Explain the Technical Steps

- **Report each action and finding in order.** “Running `nm` shows a pile
  of `cmd_*` functions” suffices. Skip retrospective tool-selection or order
  arguments, such as why `nm` preceded `objdump`, “the reasoning for choosing
  this tool first is...” or a “cost versus what it proves” table.
- **Use casual transitions.** Try “next up,” “once that's done,” “from there,”
  “worth noting,” or “the annoying part was.” Avoid “this section documents,”
  “the following table summarizes,” and “this process yields.”
- **Describe only your own experience.** Never invent security incidents,
  tool output or prompt-injection stories. Mention a genuine surprise, such as
  a false flag string, in one plain sentence in context. Never give an
  “incident” its own section.
- **Stop at the flag or answer.** One closing line is fine. Omit “Key Takeaways”
  and other bulleted lessons-learned recaps.

## Redacting Scored Answers

Use these rules when withholding literal scored answers (flag, hash, IP or count).

- Show the real command. Replace only the final scored output value with a
  bracketed placeholder such as `<sha1 build id>` or `<sha256 digest>`.
  Preserve all other output, including ELF header text and format strings.
- Follow the crypto writeups' legacy `HTB{XXXXXX_XXXXXXX_XXXXXX}` flag style.
- Omit redaction disclaimers such as “so this document contains no scoreable
  answers.” Show the placeholder alone in place of the answer.

## Splitting Mixed Command and Output

Follow `03-content-writing-style.md`. Fence commands and output separately.

```bash
sha256sum phantom_ring/agent
```

```text
<sha256 digest>  phantom_ring/agent
```

Older files under revision allow legacy `$ command` and output in
one fence. Split them in new writeups.

## Fidelity Check Before Committing a Writeup

For a supplied full draft, check each item before committing.

- [ ] Retain every real technical step and finding, regardless of length.
- [ ] Remove metadata blockquote tables, “What Is This?” / “Why This Write-Up
      Exists” sections, numbered `## 1.` / `## 2.` headings, “Key Takeaways”
      recaps and narrated “incident” sections.
- [ ] Match the casual, direct first-person `hackthebox-challenges-crypto-*` voice.
- [ ] Split mixed command and output blocks.
- [ ] Follow `05-ai-writing-avoidance.md`. No em dashes or semicolons.
      Writeups allow casual words such as “just,” “actually,” and “really”
      outside the formal article style.
