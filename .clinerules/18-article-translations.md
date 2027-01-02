# Article Translation Coverage

- [sos-translate-articles](../.agents/skills/sos-translate-articles/SKILL.md) covers locale additions, repairs, English revision syncs and bundle audits.
- [sos-site-localization](../.agents/skills/sos-site-localization/SKILL.md) covers shared menus, controls and status messages.
- [sos-translation-quality-review](../.agents/skills/sos-translation-quality-review/SKILL.md) covers independent review of a specific English and locale snapshot.

| Task | Start here |
|---|---|
| Plan a batch | [English source](#finish-english-before-translating), [coverage](#inventory-and-scope), [missing-only scope](#explicit-missing-only-exception), [claims](#claim-bundles-and-dispatch-writers) |
| Translate and review | [Metadata](#translation-scope-and-metadata), [terminology](#terms-acronyms-and-meaning), [code examples](#fenced-examples-and-formulas), [reader review](#source-aligned-reader-review) |
| Diagnose a finding | [Checker commands](#commands-and-evidence), [thresholds](#paragraph-stopword-thresholds), [exceptions](#exact-exceptions-and-generic-phrases), [CI blockers](#ci-scope-and-blocking-criteria) |
| Approve and integrate | [Render checks](#final-language-and-render-checks), [frozen candidates](#freeze-and-verify-candidates), [commit scope](#commit-and-integrate-reviewed-bundles) |

## Finish English Before Translating

Before locale edits for new or revised articles, finish and review `index.en.md`.
Verify claims, links, structure, examples and media references. Record the
reviewed SHA-256. Translate every locale from this exact file.

If English changes mid-task, pause translation. Review and record the new
source hash, sync every affected configured locale and repeat source-aligned checks.

## Select Pages From Traffic Evidence

- Before selection, record the Ahrefs target, displayed date, location scope,
  sort and row limit. Distinguish organic traffic estimates from measured visits
  and dashboard summaries.
- Include language subdomains. Normalize trailing slashes and `www` variants.
  Group ranking URLs by bundle before counting work.
- Resolve older URLs against source files, explicit slugs and aliases. The
  operating-systems comparison bundle contains commas its ranking URL omits.
- Separate articles from calculators and section listings. Exclude ranking
  evidence and validation output from committed content.

## Derive Coverage From Configuration

### Inventory and scope

- Read `[languages.<code>]` keys in `config/_default/config.toml`. Existing
  filenames never define supported languages. Store `index.<code>.md` beside
  `index.en.md` in the same leaf bundle. Preserve paths and routing metadata.
- Find nested bundles recursively with `content/articles/**/index.en.md`.
  Parse front matter. Exclude `draft: true` from published totals. Shallow
  globs miss bundles and raw counts include drafts.
- Apply changed claims and citations to every configured locale. For localized
  `tags` and `genre`, follow [rule 04](04-article-front-matter-and-media.md#front-matter).
  Use `C Sharp` in both for Netlify-compatible Hugo paths. Verify generated
  paths under the affected locale's CI config after taxonomy changes.
- Preserve standalone `<!--more-->` at the corresponding point. Translation,
  changed case or extra internal spaces defeat Hugo's manual summary.

#### Classify missing and incomplete locales

- Compare siblings with configured keys. Report missing editions before claiming
  coverage. Verify YAML, published status, nonempty translated bodies and sections.
- Before recording claims, run strict English-fallback and structure checks on
  each selected bundle. Track absent files separately from incomplete ones.
  Assign both for repair. Existing `index.<locale>.md` files with structural
  or reader-facing English findings stay incomplete until repaired and rechecked.
- The checker skips English `draft: true` even with exact bundle paths.
  In a temporary copy, change only `draft` to `false`. Confirm the summary counts
  the copied bundle. Preserve original flags.
- For unfinished candidates, enumerate actual `index.<code>.md` files and verify
  hashes against candidate records before assigning remaining locales.
  Subtract verified files from configured locales. Ignore stale ledgers and summaries.
- Follow any assigned priority for missing and incomplete locales before other
  configured locales. Record the next priority locale at each checkpoint.
  After language batches, derive the full list again before final audit,
  including `pl` when configured. One finished batch does not establish coverage.

#### Explicit missing-only exception

When the user authorizes missing files only and explicitly protects existing
translations, add only absent files. Copy existing translations byte-for-byte,
record and verify baseline hashes and leave known defects untouched. Check
the exact candidate strictly. Report inherited findings separately per locale
through final audit. Require source-aligned review and passing blocking checks
for every new locale before approval. Never claim full translation.

#### Structural completeness

- Compare headings with English. Far fewer headings suggest an older or
  incomplete revision. Count or level mismatches block approval. The strict
  gate blocks `markdown_heading_levels_mismatch`. Require a translation for
  every source section regardless of file presence or fluency.
- Whitespace counts undercount Chinese and Japanese. Compare sections, lists,
  links and visible content with the source before deciding completeness.
- For malformed source Markdown, compare intended structure across every
  configured locale. A missing space after a list marker sometimes turns an
  item into plain text. If scope permits source repair, fix the marker in English and
  affected locales without rewording. Record both source hashes, rerun strict
  bundle checks and obtain fresh review of the corrected snapshot.

### Claim bundles and dispatch writers

- Read all active registries the progress ledger references, including external
  `reserved`, `holds`, `excluded` and equivalent maps. Exclude held bundles
  even without owners. Clean worktrees and absent candidate directories never
  prove availability.
- Immediately before each batch dispatch, refresh live agents, Git status and ledger.
  Exclude modified bundles and all active claims, including concurrent additions.
  Verify selections against every reservation and hold. Choose the latest
  ledger's next unused batch ID. Unique IDs do not guarantee unique ownership.
- Before spawning writers, record all paths and full 64-character source
  hashes together. Recheck exact paths and compare freshly computed checkout
  English hashes to claims. Give each writer the verified hash. If a writer reports
  a mismatch or your own check fails, stop before candidate copying or edits and reconcile claim and source.
- On cross-run collision after dispatch, stop affected writers. Preserve
  candidates, record the collision and reselect only after a fresh ownership
  audit finds enough eligible bundles.

#### Agent assignments and handoffs

- With fixed writer count and reviewer rotation, keep authorship and review
  within assigned agents. Forbid nested writers, reviewers and audit helpers.
  Stop nested tasks before candidate reads or edits. Require the assigned agent
  to complete and report its own role.
- Repeat batch ID, exact bundle path, source hash and allowed candidate root
  on every writer reactivation or review follow-up. Never rely on conversation
  history to distinguish related bundles.
- Before each locale write, resolve the destination from the active claim and
  match the candidate `index.en.md` hash to the claim. Never reuse another
  article's locale path.

### Freeze and verify candidates

- Read the manifest schema. Verify declared English path and hash under
  `source_sha256`, `english_source_sha256` or `source_english_sha256` as
  applicable. A missing guessed key does not establish drift.
- Record the assigned reviewer and all locale changes from live baseline
  in each frozen manifest. Record changes since the previous candidate
  in a separate field.
  Request review of every locale changed from live.
- Pin only immutable evidence. For ownership, copy bundle claim and base commit
  into a separate read-only snapshot receipt. Verify its digest. Compare writer,
  reviewer, source hash and scope to the live registry. Never pin the shared
  registry itself. Unrelated updates change its hash.
- Before declaring a freeze or requesting review, verify `snapshot_path`
  resolves to the candidate directory, the manifest declares frozen status
  and the recomputed digest for the exact file set matches the manifest.
  A manifest copied from another batch does not freeze this candidate.
- Once the manifest exists, preserve all frozen files and manifest unchanged.
  Correct only in a new versioned copy. Make only the copy writable if needed,
  edit and generate a new manifest.

#### Strict checker context

- Pass the manifest's exact bundle directory containing `index.en.md`.
  The outer snapshot fails article-path preflight and supplies no evidence.
  For a checker from another checkout, pass absolute candidate `index.en.md`.
  Relative paths resolve from the checker repository.
- Absolute paths only locate candidates. Use matching release configuration
  and the full published article tree at the checker root. Sparse or scratch
  roots missing localized destinations suppress copied internal link-label
  checks. Run in the full release checkout or link its configuration and
  content into an isolated copy of the approved checker. Confirm detection
  of a known copied link label on baseline before trusting candidate results.

#### Peer review and evidence

- Map claim ID to recorded rotation. Verify reviewer and frozen bundle path.
  Wrong-reviewer reports supplement review but never satisfy approval.
- Immediately before dispatch, read and hash the manifest at the verified path.
  Compare with the claim. Never reuse earlier batch digests. Reconcile
  mismatches before reviewers read content.
- Reviewers must verify the manifest before and after review. Stop and report
  mismatches. Never review a candidate under active edits.
- Before pinning a verdict or using revision evidence, wait for the reviewer's
  final report and SHA-256. Match the complete file to the digest and preserve
  the verified version.
- Before forwarding or applying findings, verify the assigned bundle and
  English hash in the report. Compare each cited phrase to the exact source.
  Quarantine findings about other articles.

## Preserve Source Meaning and Structure

### Translation scope and metadata

Translate the full body and reader-facing metadata, including image alt text
and captions. Keep technical names accurate. Use Gurmukhi for Punjabi.

- Preserve publication dates, URLs, resource paths, code blocks, inline commands,
  shortcode names and nontext shortcode parameters.
- Omit `--cover-metadata-base <review-base>` on temporary candidates. After
  integration, include this option in strict checks on changed canonical
  bundles. Git baseline comparison catches newly missing source-backed
  `coverAlt` and `coverCaption` in changed or new locale files. Queue unchanged
  legacy gaps for repair. Describe actual locale artwork when covers differ.

#### Dates and body boundaries

- Set `lastmod` for every new or refreshed translation. In batches update and
  verify `lastmod` across all changed files. Older dates vary, so replacing
  one date misses files. Inspect raw front matter or parse YAML directly.
  The leakage checker's `read_page()` omits `lastmod`.
- Keep `lastmod` only in front matter. Duplicate metadata after the closing
  delimiter renders as prose and sometimes evades fallback detection.
  Before freezing, compare the full body tails of each source and new locale.
  Find standalone dates outside fences even when dates differ from YAML.
  Remove metadata-only lines from translated bodies. Leave English unchanged
  unless authorized. Goldmark sometimes adds such lines as table rows.
  Compare renders for intact real rows and original front matter.
- Transform only parsed bodies when scripting prose changes. Preserve front
  matter. Before freezing, reparse each changed file and verify required
  metadata, taxonomy counts and `lastmod`.

#### Taxonomy parity

- Translate generic `genre` and `tags` values. Match each `genre` and `tag`
  to its exact English meaning without borrowing categories from other topics.
  Preserve array order and count. Preserve canonical product names, model IDs,
  acronyms and proper nouns whose translation changes the reference.
- Before review, manually compare every value, order and count even after a
  clean scan. Screen identical values including single words in inline and
  block YAML lists. Record proper-name exceptions.
- `taxonomy_count_mismatch` blocks approval. Inspect reported source and
  target counts, then check order manually. The strict checker also flags
  entirely source-identical tag arrays containing at least two distinct
  reviewed English descriptors. Localize generic tags and rerun strict checks
  on the exact candidate before review.
- When aligning inherited taxonomies, compare term membership across the
  full affected locale before removing a term. An isolated lesson render
  shows its own memberships. Other pages can keep a term route available.
  Preserve the existing route or follow the route verification procedure in
  [rule 28](28-website-release-verification.md#preserve-public-routes).
- When one localized term replaces one existing term with the same members,
  add a localized term `_index.<locale>.md` at Hugo's logical term path. Obtain
  the path from the term page's `.Path`. The output URL can omit punctuation
  present in that path, such as the middle dot in Catalan. Set the term's
  `url` to the existing public route. Hugo front-matter aliases are disabled
  on this site. Add an exact locale-host redirect in `static/_redirects` for
  the natural term URL when templates construct links from the term name.
  Check the redirect match, tag index link, archive members, pagination and
  RSS. Compare the full native taxonomy graph for collisions.
- For a course taxonomy alignment that would otherwise remove a public term,
  retain each historical value as `archive-tags` or `archive-genres` on its
  original members. Keep the localized `tags` and `genre` arrays aligned with
  English. Preserve the native archive URL, ordered members, pagination and RSS
  in the pinned production render. Add a row in `data/course_archive_terms.yaml`
  only when Hugo generates a different URL or a title needs exact casing.
  Compare both native term sets for duplicate public routes before integration.
  Keep each coupled migration together when different articles share the same
  retiring term.
- When a shared archive loses enough members to retire a numbered page, check
  the configured page size and URL pattern. Add an exact non-forced locale-host
  redirect from each retired page to the last surviving page. Verify the
  destination renders and the rule leaves any real file at the old URL eligible.

### Terms, acronyms and meaning

- Preserve brands such as Brave, Epic, Puffin and Waterfox in titles, prose
  and taxonomy. Translate surrounding descriptors without turning brands
  into common nouns.
- Keep fixed glossary keys such as `ACL`, `CI/CD` and `QR Code`. Translate
  ordinary keys such as “firewall” when a conventional term exists. Translate
  acronym expansions. Include canonical English alongside the translation
  only when needed for identification.
- In prose retain acronyms but translate expansions such as “software as a
  service” even for familiar acronyms. Use clear local equivalents for common
  English technical terms except formal product names and exact UI labels.

#### Security distinctions

- “Unredacted evidence” retains sensitive details. Avoid “unedited” and
  “unremediated” because both change the meaning. Keep this evidence only in the approved private location.
- Radio detectability says nothing about encryption. Avoid French `en clair`
  and German `unverschlüsselt` for “broadcast into the open air”. Both imply
  cleartext or missing encryption.
- Use established security terms. In Catalan avoid `pesca` alone. Retain
  `phishing` or a recognized phrase conveying credential theft or impersonation.
- `hard-coded credentials` means credentials embedded directly in source,
  regardless of encoding difficulty. `input sanitization` means validating and
  cleaning input or output, excluding physical disinfection or removal.
  `data leakage` means unauthorized exposure, distinct from data loss.
  Use the established local term for `code injection` without changing meaning.
- For any such programming-security error, search related prose and taxonomy
  throughout the locale. Correct every occurrence and recheck the full bundle.

#### Locale terminology

- **Italian.** In prose and table labels, use `velocità di trasferimento` for
  `throughput` and `integrato`, `tutto-in-uno` or `con funzioni integrate` for
  `all-in-one`. Retain English only for exact UI labels or formal product names.
  Accept the standard loanword `password` in Italian grammar such as
  `gestore di password`. Retain a strict finding only for an otherwise copied
  English label.
- **Hindi.** Translate password-manager `vault` as
  `पासवर्ड मैनेजर का सुरक्षित भंडार` throughout. Search beyond flagged paragraphs.
- **Law and regulation.** Use established local acronyms. In French use
  `RGPD` for `GDPR`. Introduce `GDPR` once in parentheses only to aid source
  identification. Then use `RGPD` consistently in reader-facing metadata and prose.

### Fenced examples and formulas

#### Preserve syntax and behavior

The code-prose checker skips complete Python lint directives such as
`# noqa: E402`. Translate comments that accompany the directive. Preserve
the exact `Total tasks:` output templates in the Practical AI Workflow
fixtures. The lesson tests compare the emitted text exactly. Recheck published
fixture behavior before adding another entry to `FIXED_COURSE_PYTHON_OUTPUT`.

- Keep executable syntax, commands, identifiers and literal output. Preserve
  line count and command boundaries. Never join adjacent commands. Compare
  each translated executable block line by line with English before freezing.
- Keep configuration section headers, fields, directive keys and order exact,
  including systemd `[Unit]` and `Description`. Translate only reader-facing
  values when allowed. Compare full configuration shape against English and
  run a format-specific validator when available.
- In formulas and text blocks translate explanatory labels like `layers`,
  `KV heads`, `dimensions` and `bytes`. Preserve numbers, operators and fixed
  identifiers such as `K` and `V`.

#### Translate reader-facing examples

- Comment markers protect syntax only. Translate natural-language comments
  and instructions, including `# Build and flash for Atom Lite`. Compare each
  comment to its source and inspect code-prose findings before freezing.
- Preserve a standalone release label such as `# v4.2.2` on a GitHub Actions
  `uses:` entry pinned to a full commit SHA. Translate any prose alongside the
  label. Recheck that the action reference and release label match the source.
- Translate displayed and returned strings, even `Hello,`. Check `return`,
  `print` and log calls. Strict checks block unchanged short greetings from English.
- Translate reader-facing sample input such as YAML
  `user_input: "Hello! This is a string with non-alphanumeric characters."`.
  Preserve key and logic. Strict checks screen quoted YAML scalars for
  source-matched English sentences.

### Protect automated edits

- Protect code and markup before automated translation. Check exact placeholder
  counts before restoring protected text. Match tokens exactly. For shared
  prefixes use longest first (`@academy_home` before `@academy`) or token-aware
  mapping. Compare restored ordered URL targets with English.
- Use exact phrases or word boundaries. Matching `laybooks` inside `playbooks`
  corrupts a valid technical term.
- Before broad replacements, protect fixed asset paths such as `cover` or
  plan to recheck them. Substitutions sometimes change lowercase filenames.
  Compare every fixed path with English after edits.
- Always protect Markdown destinations before phrase replacements. Paths,
  queries and anchors belong to URLs. After restoring translated labels,
  compare every ordered target and its aligned sentence with English.

### Admit complete translations only

#### Temporary files and paths

- Require every segment. Reject truncation, missing keys or headings and
  altered table structure. Never fill failures with English. Discard partial
  translations after failed calls. Never copy or rename `index.en.md` as a
  locale placeholder. A locale filename asserts completeness.
- Write to temporary paths first. Keep drafts, failures and incomplete
  candidates outside `content/articles/`.
- Use the canonical article slug as the candidate directory name. Put versions
  above the bundle. Article-specific checks depend on this name. For example,
  the ATS Resume Improver filter preserves exact English teaching examples
  only under `ats-resume-improver-ai-powered-resume-optimizer`. Rerun the exact scan.
- `--all` covers only published bundles under `content/articles/`. For frozen
  or temporary snapshots under `.translation-work/` or `/private/tmp`, pass
  each exact bundle directory positionally. Never report candidate validation
  from `--all` alone.

#### Blocking checks and ledger status

- Before adding or replacing a file, check target-language title, opening and
  every reader-facing section. Screen against English for copied paragraphs,
  sentences, spans, metadata and English-dominant prose. Compare normalized
  bodies for exact copies despite changed front matter. Read short paragraphs
  individually. Long-paragraph thresholds miss short English sections.
- Require `tools/check_translation_english_leakage.py --fail-on-english-fallback`
  on the temporary bundle before moving into `content/articles/`. Rerun on
  the in-tree bundle before peer review or commit. On nonzero exit keep the
  file outside until every high-confidence fallback has a translation and
  the gate passes.
- Inspect every finding manually. Copied headings, labels, code examples and
  citation titles require a decision between valid exception and untranslated
  text. Record unresolved findings in the external batch report.
- Preserve standard network identifiers such as `DNS`, `IPv6`, and `N10-009`
  in translated headings. The heading check excludes the listed identifiers
  with their original case. Translate the surrounding words and check
  the changes against the rendered heading IDs.
- Preserve the canonical spelling of reviewed product names, plan names,
  and technical identifiers such as `GitHub`, `ChatGPT Pro`, `GPU`, and `RAG`
  in localized headings. The checker excludes their exact, case-sensitive
  forms from partial-heading matches. Review unchanged full headings and
  copied wording next to those names and identifiers.
- Review rendered headings through the heading screen. The copied prose span
  check excludes target headings and still inspects reader-facing examples
  inside fences.
- Missing segments or untranslated reader-facing English block creation and
  approval. Report incomplete work. Keep locales with placeholders or
  untranslated sections marked missing until a complete candidate passes.
  Count completion in the batch ledger only after strict checks on the exact
  candidate file and reading all visible sections. Filenames, metadata, writer
  claims and translated openings or bodies alone never suffice.
- Preserve unrelated edits. Before replacing older translations match current
  hashes to inspection hashes.

### Source-aligned reader review

#### Evidence per locale

- Record alignment for title, description, opening, every section and every
  reader-facing example or caption. Compare tags, alt text and captions too.
  Within each section, map each English prose paragraph to a translation or
  explicitly justified structural equivalent. Heading, list, table and link
  counts miss narrative gaps.
- Parse alignment CSV records with a CSV parser. Quoted newlines invalidate
  physical line counts and `wc -l`. Require peer verification of each mapping
  against frozen file hashes.
- Keep a locale incomplete until all reader prose uses the target language
  or each retained English term has a documented reason (proper name, official
  source title, fixed identifier, command or literal value). No filename,
  `lastmod`, script ratio or clean strict result establishes coverage alone.

#### Lists and mixed-language prose

- Translate descriptive bullets and numbered items, including framework
  summaries in unlabeled or `text` fences. Strict checks block exact English
  source items with reader prose. Inspect short items and proper-name lists
  manually. Keep untranslated lists outside the bundle until corrected and rechecked.
- In non-Latin locales inspect every reported exact source phrase in local
  prose for product names, identifiers and valid loanwords. Strict mode blocks
  20 or more distinct source-matched phrases to catch heavily mixed prose
  missed by paragraph language detection. Translate reader-facing phrases,
  rerun strict checks and inspect remaining phrases manually.
- Preserve uppercase single-letter project and test identifiers in tables.
  The paragraph screen omits those identifiers from its language score in
  standard pipe tables. Compare the descriptive cells and surrounding prose
  against the source before clearing a table finding.

#### Titles and acronym expansions

- Review `high_confidence_english_title` separately from
  `english_dominant_title_review`. Strict mode blocks clear English fallback,
  including descriptive English titles differing from source. Identical source
  titles require manual review for official product or publication names.
- `VS Code` names a product. Comparators require manual review because `vs`
  occurs in local titles. Compare source and local conventions and translate
  comparison wording as needed. Check ambiguous one-word matches against both
  titles before editing. Product names, acronyms, locale stopwords and local
  cognates alone do not prove fallback.
- Strict mode blocks unchanged lowercase expansions without local explanations
  in reader prose, lists and blockquotes. The broader checker queues bilingual
  and title-case expansions. Preserve canonical acronym keys and require a
  local gloss. Script detection alone misses the distinction between
  phonetic transliteration and translation. Require translated meaning. Peer reviewers must compare every queued gloss
  with English meaning and record a disposition.
- German, Dutch and Portuguese bilingual expansions enter manual review via
  locale markers, including recognized compound stems. Unknown suffixes leave
  strict findings intact. Require native-language source confirmation and
  a regression test before adding a marker.

#### Labels and links

- Compare titles, subtitles, descriptions, table headers, table labels and all
  link anchors (including external and bibliography links) against English
  and target meaning. Translate generic labels even inside localized rows,
  including `Link`, `Model A`, `Total certifications`, `with fallback` and
  `Plug-and-play`. Exact English labels block unless the reviewer documents
  why literal wording is required. Record both wordings in the review ledger
  and rerun strict fallback checks after corrections.
- Keep `OneDrive` and `eDiscovery`. Translate adjoining generic terms such as
  `delegation` and `hold` in prose and figure alt text. Verify interface
  labels against product documentation before retaining English.
- For references, retain an official English title only after verifying the
  exact wording at the destination. Translate author-written descriptions
  while preserving organizations and products. Keep `Snyk` but translate
  `Open Source Security Platform`. Localize anchors like `TLS RFC` while
  preserving the TLS acronym and RFC URL.
- Translate connectors between adjacent links even for fixed product or
  publication labels. Strict checks compare exact English connectors such as
  `or the` between matching ordered destinations. This comparison excludes
  fenced and inline code, HTML comments and unmatched destinations.

#### Taxonomy exceptions

- Check each genre and tag independently. Even a translated list fails for
  unchanged `online scams`. Strict checks block reviewed generic carryovers
  such as `ad-blocking`, `cross-platform`, `data privacy`, `internet privacy`,
  `open-source`, `python interpreter` and `python security documentation`.
- Retain exact taxonomy only for verified product names, acronyms or accepted
  local loanwords. Record each locale-specific reason.
- The taxonomy copy review excludes the complete labels in
  `FIXED_COURSE_TAXONOMY_LABELS` when both editions retain the same name or
  identifier. Translate any attached descriptive words and retain punctuation
  in exam codes such as `N10-009`.
- Preserve the existing `api ps ollama` and `16gb vram` taxonomy labels for the
  Ollama endpoint and the cited memory capacity. Keep descriptive tags such as
  `api ps ollama tutorial` in the copy review.
- `LOCALIZED_TAXONOMY_LABELS` recognizes reviewed complete terms such as French
  `compensation`, Dutch `Software-engineering`, and German `GitHub-Repository`.
  Match the full label and locale before normalizing punctuation. Keep copied
  English descriptions and unreviewed compounds in the report.
- If English tags include `Chocolatey`, preserve `Chocolatey`, `Puppet`,
  `Chef`, `Ansible` and `DoD STIG` exactly wherever present. Strict checks
  detect missing canonical tags in this context.

#### Shortcodes and player verification

- Translate reader-facing `description`, `caption`, `alt` and author-written
  `title`. Preserve official video titles, IDs, keys and fixed parameter values.
  Unchanged multiword descriptions, captions and alt values block approval.
  Compare translated titles and other visible values for partial carryover.
- Dutch `Home Assistant-hub` passes for exact English figure alt
  `Home Assistant Hub`. Translate generic descriptions in other figure fields.
- Preserve source `youtube enable="true"` literally in every locale. Render
  edited shortcodes with `privacy.youtube.disable = true`. Verify expected
  player ID, localized accessible title and matching VideoObject name.
  Hugo rejects translated keys with characters parsed as positional arguments.

## Keep the English-Fallback Gate Runnable

### Regression suite and CI

- From repository root run `python3 tools/test_translation_english_leakage.py`.
  Never use `python3 -m unittest tools.test_translation_english_leakage`.
  The checker imports as a top-level module, so package invocation fails
  before tests run.
- `tools/check_translation_english_leakage.py --all` exceeds 10 minutes on
  the current corpus. Set at least 30 minutes in
  `.github/workflows/translation-english-fallback.yml`. Confirm complete CSV
  and inspect high-confidence prose findings before passing.
- Feed raw Markdown to avoid double cleaning. For mixed phrases tokenize
  each line once and validate gaps from token offsets. Never compile regexes
  per phrase window.
- Count only sources passing the audit's `read_page` and `published` filters
  in `--all`. Keep a draft regression fixture for count changes.

### Exact exceptions and generic phrases

#### Links, tables and figures

- Preserve a standalone RFC number when a citation points to the same numbered
  document at the RFC Editor. Translate any descriptive link wording beside the
  number. Check the URL's document number before accepting the citation.

- On first-party links to the exact subject, preserve standalone names including
  bold `Ansible`, `PowerShell` and `Python`. Accept German `Setup` in translated
  labels. Translate surrounding descriptors. Copied phrases still trigger findings.
- Preserve table exemptions `Azure`, `Server 2019` and Cisco's `AMP for Networks`
  for those exact products or features. Translate surrounding prose and headings.
- Accept standalone `model` in Catalan, Dutch, Polish and Romanian tables
  and exact French header `Description`. Translate longer labels including
  `Model A`, `Fortinet Score` and `Service Description`.
- Retain OpenRouter endpoint IDs `A` and `B` in routing tables and formulas.
  Only tables with English header `Illustrative endpoint` qualify for this
  exception. Standalone `A` elsewhere still triggers a table finding.
- Preserve `OnlyKey FIDO2 U2F` and `Yubico YubiKey 5 Series` only as complete
  fixed-name figure alt exceptions. In longer values retain model and protocol
  IDs and translate descriptors such as `Security Key`.

#### Adding strict checks

Require a confirmed generic English phrase and a narrow regression fixture.

- Translate capability `GPS wardriving` while retaining GPS, Wi-Fi and product names.
- In Chinese translate generic `workforce` in prose and visible metadata.
  Retain complete capitalized official program names such as DoD Cyberspace
  Workforce Framework.
- In Arabic translate `tokens-per-second` and `draft-token` for reader-facing
  measurements or settings. Preserve code and URL identifiers.

### Scripted repairs and recovery

#### Before writing

- Work in isolated candidates. Validate Markdown splits on `---`. Python
  `text.split('---', 2)` returns prefix before opening delimiter (part 0),
  front matter (part 1) and body (part 2). Assert expected metadata keys.
- Locate closing `---` in the current file. Index relative to the split body,
  never the whole file, rebuilt front matter or another source or target revision.
- Anchor multiline repairs to verified section boundaries. Assert section
  anchors before replacements. Before batch edits require each intended
  phrase exactly once. Inspect rewritten lines and validate complete output
  in memory before writing.

#### Recover omissions

- For missing sections, insert at the corresponding localized heading or
  verified structural boundary in each locale. Never anchor on English heading
  text. Check the full ordered heading sequence against English for exactly
  one insertion.
- Align segments before restoring sentences. Missing proposed wording alone
  never proves missing meaning. Add only omitted ideas or qualifiers and
  reread the entire paragraph for repeated claims.
- Compare ordered links, tables and shortcodes against source before and after
  insertion. Reuse references, remove duplicate related-link tables or entries
  and confirm each source target appears once in expected order.

#### Verify or restore

- Compare paragraph and Markdown structure counts plus complete heading, list,
  link and code-fence sequences before accepting writes. Compare translated
  table dimensions and divider structure. Expect different cell text.
- On neighboring prose damage, restore the affected locale from its recorded
  pre-edit snapshot. Recover the affected section from the source-aligned
  translation, reapply the anchored repair and rerun full bundle checks.
- For front matter damage alone, reattach verified seed metadata to the
  intended translated body from the pre-edit recovery snapshot. Never lose
  valid body repairs by replacing the candidate wholesale with its seed.

## Validate the Result

### Coverage, routing and markup

- After generation check every configured language for every selected bundle.
  Parse each changed file's YAML. Compare nontranslated metadata, code,
  link targets, shortcode parameters and heading levels with English.
- Check internal destinations on the target domain. For English-only lessons
  use verified absolute English URLs in source and translations. Indicate the
  language in translated link text. A localized hub whose entire lesson outline
  links to English may identify the language once next to the outline.
  Preserve established heading IDs when adding a language label to a heading
  link. Inspect rendered links because relative paths resolve on locale
  subdomains. If the checker flags an intentional language-host difference,
  verify the destination path and the absence of a local edition.

#### Emphasis and separators

- Compare bold and italic placement to English meaning. Verify paired markers
  line by line. Equal totals hide unpaired delimiters. Keep whitespace outside.
  Goldmark leaves `** label**` and `**label **` literal. Verify repaired
  `<strong>` in Hugo.
- Exclude thematic breaks from emphasis. Hugo displays standalone `__` as text.
  For shared malformed separators, change each affected edition to `___`.
  Compare paired body renders. Require one `<hr>` per literal paragraph and
  unchanged surrounding prose and markup.
- Keep bold spans to scannable terms or phrases. Never split words, compounds,
  grammatical particles or grapheme clusters, especially between base
  characters and combining marks.
- Use exact source-matched spans or parsed Markdown tokens. Avoid document-wide
  offsets and count-based substitutions. Before the next section, inspect each
  changed sentence for duplication, broken words and misplaced delimiters.
- Keep complete emphasis inside link labels, as in `[**localized label**](URL)`.
  Never cross either bracket. Verify rendered link text.

#### Script-specific boundaries

- **Japanese and Chinese.** Inspect boundaries manually. Automated split-word
  checks skip both because words lack separating spaces. Verify punctuation
  in Hugo before freezing.
- **Japanese particles.** Ignore leading unordered-list markers when pairing
  emphasis. Inspect rendered linked and adjacent bold terms before declaring
  a particle emphasized. Keep particles outside strong spans.
- **Japanese inline code and closing parentheses.** Adjacent prose sometimes
  leaves literal `**`. Inspect both ends. If a space after the closing marker
  leaves the opening marker literal, add a half-width space before the opener
  too or rephrase. Keep quotes outside, as in `「**Negativo17**」`. Verify
  intended `<strong>` on the exact article with pinned Hugo.
- **Japanese acronyms.** If CI Hugo leaves `**楕円曲線暗号（ECC）**です` literal,
  move the acronym outside emphasis as `**楕円曲線暗号**（ECC）です`. Confirm
  rendered strong span and natural spacing.
- **Arabic.** A conjunction touching bold inline code sometimes exposes `**`.
  Rephrase to attach the conjunction to an Arabic word with space before the
  opening delimiter. Preserve command and emphasis. Verify pinned Hugo emits
  `<strong><code>…</code></strong>` and rerun strict checks.

#### Render evidence per changed locale

- Inspect the entire rendered article, including untouched paragraphs. Outside
  `pre` and `code`, look for literal `*`, `**` and `__`. Valid emphasis
  produces `<em>` or `<strong>` without visible markers. Unescaped delimiters
  fail until reviewed and fixed. Review intentional escaped asterisks separately.
- Compare rendered `<strong>` and `<em>` with source meaning, excluding theme
  translation and edit controls. Record results per locale. For literal markers,
  report both HTML and pinned Markdown lines. Verify the Markdown line before
  editing. Record each remaining marker's disposition.
- After repairs rerun strict checks on the exact candidate. Raw HTML
  `<strong>` sometimes renders correctly yet fails Markdown strong-marker
  counts against source. Prefer aligned Markdown and intact link boundaries.

### Screen English copy and read for meaning

#### Approval standard

- Preserve the source distinction between multi-factor and two-factor
  authentication. Never reduce MFA to 2FA or expand 2FA to MFA.
- Translate attribution notes only from the current article. Verify each
  citation summary's claim and URL against English before retention. Copied notes from
  other articles risk introducing unrelated claims.
- Before approval compare every locale's title, description, opening, all
  sections and reader examples against English. Source prose in any segment,
  including copied clauses within localized paragraphs, or any section without
  translated reader content requires `CHANGES REQUIRED`. Block freeze, commit
  and integration until translated and reviewed again.
- Retain English only for exact product or organization names, fixed IDs,
  source or citation titles, commands and literal sample values. Record reasons
  in review reports. Record screened locales and every finding's resolution.

#### Segment scan

- Scan visible front matter, headings, inline labels, paragraphs, table cells,
  list items, captions and alt text. Flag unchanged multiword prose, identical
  headings even when short, English fragments in mixed headings and prose
  detected as English. Exclude code, URLs, shortcode syntax, product names
  and technical identifiers from automatic prose findings.
- Compare full paragraphs, sentence-sized segments and unchanged spans of
  eight or more words. The checker also queues five-to-seven-word spans with
  English stopwords, including short clauses beside legal or product names.
  Translate copied prose and connectors while preserving official names.
- Treat language detection as screening only. English names and link labels
  distort short technical pages. Inspect script and surrounding text before
  replacing flagged translations. Review every flag in context and translate
  copied reader prose before freezing hashes.

#### Paragraph stopword thresholds

Screen individual paragraphs and whole articles. A low overall ratio hides
English paragraphs or clauses. The checker screens paragraphs with 10 or
more Latin-word tokens. Apply the first matching threshold.

| Paragraph | English stopword ratio |
|---|---|
| Arabic, Bengali, Hindi, Japanese, Punjabi, Russian or Chinese with at least 15 Latin-word tokens | 0.25 among Latin-word tokens regardless of nearby local characters |
| Other eligible paragraphs under 30 tokens | 0.35 |
| Remaining paragraphs with 30 or more tokens | 0.28 |

These thresholds queue manual review. Check each flag against English.
Translate reader prose before approval. Preserve context-confirmed entities,
Latin product names, fixed identifiers, literal data and runtime output.

#### Whole-file read

- After screening, read the full article once in every target language against
  English. Require the peer reviewer to repeat this read and justify every
  retained English term individually. Filename, nonempty body, script sample
  or ratio, detector score, clean strict counts and translated headings alone
  never prove coverage or fluency.
- Repeated ordinary English words such as `single-user`, `trials`, `median`,
  `default` or `monthly` despite direct equivalents mean incomplete work.
  Search every section for similar mixing. Preserve product names, acronyms,
  model IDs and accepted technical terms. Translate generic and connective text.
- Preserve canonical DoD titles `Office of the Chairman of the Joint Chiefs of Staff`,
  `Under Secretary of Defense for Personnel and Readiness` and
  `Under Secretary of Defense for Intelligence and Security`. Only fragments
  inside complete source-matched titles on the same target line qualify for
  mixed-script suppression. Translate surrounding prose. Other copies still flag.

### Review findings by element

#### Link labels and placement

- Align Markdown labels by unchanged destination and order. Review identical
  descriptive labels of two or more words even inside changed paragraphs,
  multiword source labels embedded in longer translations and generic single
  words like `here`, `click`, `download` and `documentation`.
- Translate generic wording. Retain verified official titles, product names
  and fixed identifiers. Accept single words for proper names, identifiers
  or established local terms. Valid complete labels include German `Website`,
  Dutch `website` and French `documentation`.
- Dutch `Twee-factor-authenticatie` translates `Two-factor authentication`.
  Only this shared-word comparison accepts `factor` as a Dutch cognate.
  Unchanged English labels still block.
- If English URL words flag a product-only link, add a localized description
  such as the product's setup guide. Preserve proper name and URL. Rerun the
  blocking check.
- Translate descriptive labels in place. Adjust articles, prepositions, case,
  gender, number and word order. Reread each whole sentence after editing.
  Compare surrounding sentences with neutral placeholders for inline links
  to expose English below normal span thresholds after label removal.
  Translate around product names and preserve targets.
- Compare each occurrence, including repeated URLs, to its original sentence,
  list item, step or table cell. Keep links inside the corresponding passage.
  Count and order alone miss migration to another claim or past sentence end.

#### Headings and glossary

- The heading-copy screen compares visible labels. It ignores a trailing
  explicit heading ID such as `{#find-code-owner}`. Preserve existing IDs
  and continue verifying incoming fragments in rendered Hugo output.
- Keep uppercase `JSON` in headings for data-format exercises. Screen the
  surrounding wording and keep unchanged English headings in review.
- Preserve `GitHub Issues`, `Strata`, and `Kanban` when they identify the
  product, project, or method in a localized heading. Recognize `SD-WAN` and
  `SDWAN` as acronym spellings. Keep descriptive wording in scope for review.
- The French heading screen excludes reviewed shared words such as
  `configuration`, `module`, and `service` from fragment matches. Keep exact
  heading matches and neighboring English words in review. Check every
  cleared course finding against its visible heading before accepting a new
  shared word.
- Apply shared-word exceptions per locale. Examples include Catalan `model`,
  Dutch `lab`, German `Routing`, and Portuguese `compare`. Translate copied
  expansions and surrounding English words. Keep the existing rendered heading
  ID if the reader-facing label changes.
- Keep uppercase `GRE` in tunnel headings. In German, French, Italian and Dutch,
  `tunnel` also appears in local usage. Keep exact English headings and
  descriptors such as `checks` in review.
- Treat shared words such as Catalan `campus`, German `Firmware`, French
  `impact`, and Dutch `uplink` as local words in mixed headings. Review the
  surrounding wording and continue reporting exact copied English headings.
- Apply the same heading check to `deepfakes` in German, Dutch and Portuguese,
  `firmware` in Dutch, and `cloud` in Romanian. Verify local wording around
  the term and retain exact English heading matches in review.
- Review short identical headings for brands, acronyms and cognates. Every
  unexplained `English_reader_heading_copy` blocks approval even with zero
  `--fail-on-english-fallback` findings. Strict mode does not block these.
  Localize descriptive wording around official terms, acronyms and designations.
  For each unchanged heading record locale and disposition in the author report.
  Require peer verification.
- `copied_english_acronym_expansion` blocks approval. Keep the acronym key
  and translate its expansion. Include full English only beside a localized
  explanation where needed at first definition.

#### Table cells

- Keep Packet Tracer device names, network lab endpoints, port identifiers and
  run labels in the corresponding source-aligned cells. The checker recognizes
  reviewed Network+ inventory, port map, endpoint and fault record identifiers.
  Translate adjacent role descriptions and fault observations.
- Inspect the source-aligned row for every `English_reader_table_cell_copy`
  before approval. Strict checks block source-matched descriptive cells such
  as `Split strategy` and `Layer split`. Manually review all other queued cells.
- Translate headers, method names and explanatory labels. Preserve fixed
  product/model names, identifiers, commands and numeric results. Document
  precisely why each unchanged flag qualifies as a product, status, identifier
  or fixed value.
- Preserve the exact historical MCSE credential pair
  `Cloud Platform and Infrastructure, Data Management and Analytics` in its
  table. Neither track alone nor generic `Total certifications` qualifies.
- After edits rerun `tools/check_translation_english_leakage.py` on affected
  bundles and recheck `copied_english_table_cells` before approval.

### Fenced examples and structural validation

#### Reader-facing and unlabeled fences

- Inspect fences separately. The prose checker includes `text`, `plaintext`
  and `markdown` templates, forms, dialogues and documents. It excludes
  executable and other code from this prose pass. Translate labels and
  explanations, preserving syntax and placeholders.
- Exclude commands, code and data-only examples from prose review. Keep
  MAC/OUI records, hashes and literal data intact even in `text`. Preserve
  runtime diagnostics and expected validation output exactly, including
  permission errors and required `PASS:` results. Localize surrounding labels.
- Mark literal directory names with a trailing slash in a rooted text tree.
  Keep the root at the first line and indent its child directories. Translate
  reader instructions in the same fence. Check that copied prose still fails
  when the directory tree renders correctly.
- Preserve device identifiers and the `))` radio-link connector in text
  topology diagrams. The checker excludes a complete row of device identifiers
  joined by this connector. Translate descriptive labels on those rows and
  elsewhere in the diagram.
- In unlabeled fences inspect `copied_unlabeled_fence_line`. Translate
  explanatory placeholders and labels alongside addresses, model identifiers
  and literal values. Preserve those fixed values.
- Costs, percentages, quantities and numbered timeline phases still need
  review despite numbers, currency or arithmetic. Justify exclusions for
  data-only rows, fixed output, commands and identifiers. Translate decision
  labels and instructions around arrows. Retain unchanged arrow lines only
  for identifier/path mappings or literal data and record why.
- Compare complete `text`, `plaintext` and `markdown` examples line by line.
  Block approval for unchanged reader labels or instructions even inside
  localized samples. For every `copied_reader_fenced_line` and
  `copied_unlabeled_fence_line`, translate reader wording or document the
  specific fixed output or literal data exception. Preserve paths, commands,
  placeholders and structured values.
- Preserve the exact pilot validator output, the `Total tasks:` count format,
  and option examples such as `--status open|done` and `--format text|json`.
  The mixed-phrase check masks only the registered literals in `text` fences
  for those lessons.
  Translate the instructions around each literal, and compare the preserved
  message or argument values with the distributed lab.
- Preserve the quoted `Loading model` response in the Hermes backend
  lesson's fenced HTTP 503 example. The mixed-phrase check masks the
  exact response string in that lesson's `text` fences. Translate its
  surrounding explanation and check the response against the llama.cpp
  server documentation.

#### Executable fences

- Match fence language to syntax. Put PowerShell `#` comments in PowerShell,
  never `cmd`. Wrong labels hide comments from language-aware checks and
  misrepresent execution.
- Inspect every human-readable string and comment, including unsupported
  formats and values below strict thresholds. Translate examples such as
  commit subjects. Preserve valid syntax, runtime output, IDs, paths and
  command names. Strict checks block copied code prose with at least five
  words and English stopword density of 0.16 or higher.
- Treat unchanged comments and sample strings as manual findings. Review
  flagged output in context.
  Document retained English. Exempt fixed diagnostics and identifier-only
  values. Never automatically exempt `start`, `stop`, `ready` or `done`.
  These sometimes label controls or instructions.
- Translate generic Packer `image_description` values such as `My custom image`
  and repeated prose while retaining valid JSON or HCL.

**Checker coverage**

- Azure CLI (`azurecli`/`azcli`) comments and human-readable assignments
  such as `Description`, `Message` and `Title` in executable fences.
- Comments and common output calls in shell, PowerShell (`powershell`/`pwsh`),
  Python, JavaScript/TypeScript, C/C++, Java, C#, Go, Rust, Swift, Kotlin,
  PHP, Lua, Scala and Groovy.
- Visible text and accessibility labels in fenced HTML, including single words.
  Translate unchanged module, class and function docstrings in Python while
  preserving code structure. The checker screens docstrings in parseable Python fences.
- Inspect YAML `name:` and `msg:` block scalars line by line, including
  continuations. Translate all visible prose. The checker scans these fields
  without validating meaning. It lacks full language parsing. Inspect strings
  and markup manually in every other executable fence, including template
  literals, UI labels and generated sample text.

#### Literal teaching examples

The Actions lesson preserves the exact unittest command, first-line retention
value, and success message in its text fences. The mixed-phrase check masks
these three literals only in the Actions lesson's text fences. Translate
adjacent prompt instructions and check the literals against the lab archive.

When prompts target exact English words or sentences, preserve them in every
locale and translate instructions. Compare quoted removal or matching rules
against example text, preserving order and duplicates.

In ATS Resume Improver preserve the exact banned-word list and quoted
filler-opener example. Mixed-phrase checks exempt these literals only in
this bundle and still screen ordinary prose. Translate “applicant tracking
systems” and “context window” while preserving ATS.

#### Structural parity and rendered headings

- Before approval compare ordered fences with English. Require every reader
  `text`, `plaintext` or `markdown` example exactly once per locale with all
  fields and lines. Missing examples and shortened sections fail completeness
  despite file presence or clean scans.
- Compare ordered heading levels, table shapes and ordered/unordered item
  counts. Distinguish intentional local formatting from omissions. Repair
  confirmed omissions before peer review.
- Keep bold spans inside individual Markdown table cells. Matching totals
  hide cross-cell delimiters. For `markdown_cross_cell_bold_rows_mismatch`
  inspect the numbered table and row, counting header and separator.
  Validate affected cells and rerun strict checks.
- Count equivalent Setext and ATX headings equally. Underline with `=` for
  level 1 and `-` for level 2. Hugo derives multiline Setext IDs from the final
  text line. Verify fragments against rendered IDs after edits.
- Compare rendered Hugo heading levels in order against English. Source checks
  requiring whitespace overlook malformed headings like `#はじめに` and hide
  missing or misleveled sections.

### Run the checker and resolve findings

#### Commands and evidence

- Run `python3 tools/check_translation_english_leakage.py content/articles/<slug>`
  for each finished bundle. For repository audits run
  `python3 tools/check_translation_english_leakage.py --all --csv <report.csv>`.
- Run after writing temporary candidates before integration and again on frozen
  in-tree review snapshots. Nonzero exit blocks approval pending correction
  or specific justification. Inspect all reader metadata and prose, resolve
  confirmed copies and record false positives before peer review. Never approve
  solely on a clean checker result.
- Regenerate saved reports from current English and translations before repairs.
  Inspect exact flagged text. Technical names, UI labels, bibliography titles
  and mixed scripts cause false positives. Never replace files from summaries.
  Record live path, exact phrase and disposition for each fallback or exception.

#### Paragraph classification

- The checker flags missing locale files, empty bodies, repeated English paragraphs,
  sentences, descriptive fence lines or spans, English stopword dominance,
  missing expected scripts and exact English reader metadata.
- `copied_english_body` blocks even with translated front matter. Inspect opening
  lines too short for detection. Descriptive `copied_english_opening` blocks.
  Retain product-only comparison headings only after ruling out untranslated
  reader-facing wording.
- Repair English-dominant short paragraphs regardless of surrounding translation.
  One high-confidence English-dominant reader paragraph, one exact English
  paragraph or one long copied reader list item triggers strict blocking.
- Exclude title-cased references and list entries, linked bibliography entries,
  linked name-only list items, code, headings, Markdown table rows, shortcodes
  and paragraphs with substantial expected script from this prose blocker.
  Review through dedicated findings, including copied descriptive cells.
  Inspect mixed-script flags in context for product names and source titles.
- Keep localized bibliography headings in `REFERENCE_HEADINGS` to distinguish
  citations from prose. Count accented Latin words whole before comparing
  English and locale stopwords. In Italian keep apostrophes inside elisions like
  `all’anno` so the preposition never counts as English `all`.

#### Links and reader verbs

- Localize surrounding sentences and connectors in linked product or
  organization lists. English `and` or `or` before the final Markdown link
  triggers strict CI failure. Preserve official names and destinations.
- Confirm the exact label and paired destination in reports. An unrelated
  first-party link never converts an external product label to an article link.
  For localized siblings, translate descriptive first-party labels without URL
  changes. Unchanged English labels block when destination titles have
  translations. Keep exact `StartMail` on
  `/articles/secure-email-service-startmail/`. Translate `StartMail review`.
- Accept French `guide` inside localized internal labels. Exact label copies
  and independently flagged shared wording still require review.
- Translate source-matched verbs such as `offers`, `provides`, `includes` and
  `supports`. These block even within otherwise translated paragraphs.
  Compare full sentences against English before editing Spanish `uses` or
  French `supports`. Preserve grammatical local wording and record false
  positives in the batch report. Spanish `uses` derives from `usar` in
  `no lo uses`. The Spanish exception covers only this exact word.
  Still inspect the sentence for English.

#### Acronym detection and thresholds

- Treat parenthetical exam objective numbers in ATX headings as heading
  annotations. Review their localized wording and section anchors through the
  heading checks. Continue screening acronym expansions in lesson prose.

- Check repeated keys independently. Strict mode blocks unchanged glossary
  expansions even without English stopwords. Inspect substantial copied phrases
  in partial translations. Retain canonical English only for identification
  beside a localized expansion. Repeated key tokens never count as local wording.
- Alongside canonical English, require at least six target-script letters for
  CJK. In German and Dutch a single localized compound needs at least eight
  letters. Other Latin-script languages need at least two localized words.
  Accents alone never clear copied English.
- Preserve fixed keys like `CI/CD`, `DDoS` and `QR Code`. Glossary screening
  covers mixed-case and slash-separated keys, `QR Code` and `Qubit`. Definition
  lists use the dedicated key check. Restore any `missing_acronym_key`
  blocker from English and localize the expansion.
- Check unchanged parenthetical expansions in prose, lists and blockquotes,
  including compounds like German `NFC-Zahlung`. Queue bilingual expansions
  and non-Latin key transliterations for peer review. A fixed acronym alone
  in product or tool lists is no expansion.

#### Exact terminology and table exceptions

- Review unchanged one-word terms. Keep only accepted local forms like
  `JavaScript`. Exact taxonomy exemptions apply to `Python-Interpreter`/
  `python-interpreter` in German and Dutch and `cloud computing` in German,
  Italian and Romanian.
- Compare flagged cells against localized rows in the same table even after
  row or column reordering. Restrict `TABLE_FIXED_NAMES` to reviewed exact
  products, standards and fixed values. OpenRouter `A` and `B` use a separate
  table-context check. Never add broad exemptions. Require source and target
  row comparison, confirmed product/standard/literal status and a regression
  fixture before adding an exact value.
- Keep `GitHub Enterprise Server` and `Plex Media Server` in comparisons.
  Translate `GitHub Enterprise Server Settings`, `Plex Media Server Settings`
  and generic headings such as `Total certifications`.
- Use `TABLE_SHARED_TERMS` only for complete labels shared by the target
  language. Preserve `Control` in Catalan, Spanish and Romanian,
  `Situation` in German and French, and `Question` in French.
  Translate longer English cells such as `Control requirements` and
  `Question to review`.

### CI scope and blocking criteria

#### Workflow coverage

The `Translation English Fallback Check` workflow separates two checks.

- **Changed bundles.** `--fail-on-english-fallback` checks bundles changed in
  the current push or pull request. Missing configured locales and source
  structure mismatches block. For one local candidate, pass its exact bundle
  directory to `python3 tools/check_translation_english_leakage.py --fail-on-english-fallback`.
- **Published corpus.** `--fail-on-english-body-fallback --all` catches copied
  and English-dominant bodies without failing unrelated legacy findings.
  Use recursive configured-locale inventory for whole-corpus coverage.
  Changed-bundle results alone never establish this.

Compare visible body text to `index.en.md` before approval. Maintain a regression
test blocking identical English bodies despite localized filenames and front matter.

#### Strict and manual findings

- Strict blockers include exact English bodies, copied English verbs,
  unlocalized glossary or lowercase parenthetical expansions, copied labels
  for localized first-party articles, copied calculation labels in visible
  formulas, a single high-confidence English-dominant reader paragraph,
  multiple copied paragraphs, English-dominant prose, missing expected
  scripts, copied openings and linked-list connectors, English-heavy code
  comments or sample values, copied descriptions, image alt text, captions
  and high-confidence English titles differing from source.
- Metadata parsing covers quoted, plain, folded and literal YAML scalars.
  Review exact copied titles for valid products and proper names. CSV queues
  retained `vs` comparators without blocking on the abbreviation alone.
  Preserve product names. Translate connectors as needed. An English brand
  list alone fails title localization.
- Before approval review broader findings for short copies, reader examples,
  headings, exact titles, taxonomy outside reviewed generic labels and false
  positives. Translate descriptive values. Document verified official names
  and fixed values retained exactly.

#### Short phrases and reference labels

- In Bengali, Hindi, Arabic, Japanese, Punjabi, Russian and Chinese check CSV
  matches of two-to-six-word source phrases even when strict paragraph ratios
  pass. Translate reader phrases. Justify retained verified names and fixed settings.
- Verbatim copies of reviewed generic descriptors such as `Multi-Gigabit` and `Hardware Controller`
  block. Add narrow regression fixtures before new descriptors. Unchanged
  generic anchors such as `Link` also block. Translate bibliography labels
  without changing URLs. Accept standard local compounds like German
  `Python-Website` with shared technical loanwords.
- Preserve Amazon Web Services (AWS), Microsoft Azure and Google Cloud Platform
  in cloud references. Translate suffixes such as `Security` and
  `Security and Compliance`. Strict mode blocks the three exact copied labels.
- Preserve Chocolatey brand and destinations. Translate
  `Chocolatey documentation on Puppet integration`,
  `Chocolatey module documentation for Ansible`,
  `Chocolatey documentation on package creation`,
  `Chocolatey Official Website` and `Chocolatey Documentation`. Localize
  generic wording in `NuGet Package Manager`, keeping the product name.
  Each exact English label blocks.

#### CSV code findings and YAML values

- Review `copied_reader_fenced_lines`, `copied_unlabeled_fence_lines` and
  `copied_reader_code_prose` separately from `exact_english_sentences`.
  Distinguish fixed examples and comments from article sentences. Resolve
  every `copied_reader_code_prose` before approval even with clean article
  prose. Translate comments, help text and natural-language sample or command
  strings. Preserve command syntax. Record specific reasons for fixed runtime
  output, identifiers and literal data.
- In YAML inspect `name:` at top, mapping and list-item levels plus `msg:`.
  Translate visible wording. Preserve technical package names and identifiers
  used as literal data.
- In YAML and unlabeled YAML-like examples, localize natural-language
  `description:` where allowed, including `description: Uplink to Core`.
  Preserve key and interface name.
- In evaluation records, translate top-level `job` and `input` strings plus
  string lists `variants`, `acceptance` and `record`. Preserve schema, keys,
  placeholders, paths, IDs, statuses and other machine data. Strict mode
  reports copied wording as `copied_english_yaml_evaluation_record`.

#### Source structure and fragment links

- Inspect checker flags for emphasis splitting words. Compare ordered heading
  levels, table row/cell shapes, ordered and unordered list counts per section,
  link targets and order, shortcode sequences and fence language inventories.
  Check each flagged item against source and restore omissions before review.
  Matching shapes alone never prove completeness.
- Strict `--fail-on-english-fallback` blocks every `markdown_*_mismatch` and
  taxonomy-count mismatch regardless of prose results. Inspect aligned items
  or sections, restore and rerun strict checks.
- For localized headings translate fragments on same-page and canonical
  root-relative `/articles/<slug>/` links. Preserve path and query. Match
  heading ordinal in English and destination locale, then confirm actual ID
  in pinned Hugo output per changed locale.
- Keep destination articles in the checker checkout. Changed cross-article
  fragments require canonical destinations with published English and
  requested-locale leaf files and aligned generated headings. Strict checks
  still block changed paths or queries, unresolved destinations, changed
  external or noncanonical links and changed explicit heading IDs.
- Course hub fragments follow the same heading comparison for canonical
  root-relative `/<course>-start/` links without queries. Both hub editions
  must declare `course_landing: true`. The hub heading evidence only clears
  the target URL difference. Review heading or list mismatches in the linking
  lesson separately.
- For an English-only destination, change the root-relative URL to the same
  path on `https://simeononsecurity.com` and identify English in the
  localized link label. The strict structure checker accepts this change
  when the checkout has a published English leaf at the exact path and
  lacks a leaf for the requested locale. Retain the exact source fragment
  when it points to an existing English heading. Queries, changed or absent
  destination fragments and custom routes stay in review. Copied labels
  still receive a prose check. Confirm the rendered URL, heading ID and language
  label before accepting the link.
- Hugo `markup.goldmark.parser.autoHeadingIDType = 'github'` keeps non-ASCII
  letters, drops combining marks, hyphenates spaces and appends numeric
  suffixes to duplicate generated IDs. Verify anchors with repository Hugo.

### Final language and render checks

#### Review each locale before freezing

- Scan all prose for style violations. Latin-letter filters miss paragraphs
  entirely in other scripts. After final edits scan every changed Punjabi,
  Bengali and Hindi file for other Indic letters or words, even beyond reviewer
  examples. Expected script alone never excludes mixing. Exclude shared
  punctuation such as danda.
- Compare reader prose, table cells and repeated section rows with English and
  expected target language. Inspect parallel German, French, Italian and other
  files for carryover. The English gate misses copies from other locales.
- Strict checks block generic `incident response`, `best practices` and
  `supply chain` even within mixed sentences. Translate unless a product,
  publication or organization name requires English. Record exceptions.
  Reviewed phonetic spellings of `incident response` in Bengali, Hindi,
  Punjabi and Japanese and `supply chain` in Japanese also block.
- A locale extension supplies routing only. Run blocking checks before adding
  any candidate to `content/articles/`. Manually inspect English-dominant
  headings, sentences, cells, metadata and link labels. Document necessary
  source-language publication titles and product or organization names.
  Localize descriptive labels such as `Best Practice Framework`.
- Exempt entire Windows path cells, e.g.
  `AppData\\Local\\` and `C:\\Users\\username\\AppData\\Local\\Temp\\`.
  Preserve source-matched cells containing only an inline-code file path or
  a fixed lab command such as `check.py validate`. Review adjacent wording.
  Accept identical words only as valid full local
  cells such as French `Action`. Review longer `Action required`.
- Allow Italian and Dutch first-party `privacy` in localized labels.
  Keep exact-copy and other descriptor checks such as `guide`.
  `Privacy sui social media` and `Privacy op sociale media` localize
  `Social Media Privacy`.

#### Exact interface labels

- To help readers locate browser or application controls, pair necessary
  English labels with concise local glosses in every instruction. Translate
  surrounding sentences. Put exact interface text in inline code and keep
  the local gloss outside it. Record the label and gloss as justification.
- Compare whole instructions with English after glosses. Preserve action verb,
  context and matching punctuation. Reject duplicated opening quotes and
  unclosed parentheses after clipped replacements even on strict passes.
- For release-specific walkthroughs verify strings against official localization
  resources for the named release. General support pages sometimes lag.
  On mismatch update English and every locale. Freeze and review the new hash.

#### Render large multilingual batches

- Render a copied subset with real Hugo templates. Pass locales in an explicit
  shell array. A multi-locale scalar as one argument combines invalid locale
  names and destinations.
- Hugo 0.169 rejects `--resourceDir`. To isolate copied render resources set
  `resourceDir` in a task-scoped TOML overlay after locale config in `--config`.
- Before starting the matrix, run
  `hugo config --config config/_default/config.toml,config/language/<locale>/config.toml,<overlay>`
  with the exact build config list. Verify effective `baseURL`, `timeout` and
  `resourceDir` for the intended locale and temporary paths.
- Map each locale source to its permalink with
  `hugo list all --config <build-config-list>`. Front matter `slug` or `url`
  sometimes changes output paths from bundle names.
- Record fresh exit status, log and expected article path per locale. Verify
  output files exist. Stale files prove neither overlay use nor build success.
- Check expected article path and exact `lang` value. Stop at whitespace or
  `>` and exclude attribute quotes. For `<html lang="fr" itemscope>` expect
  `fr`. Consuming later attributes produces false mismatches.
- Inspect language metadata, article text, image paths and structured data.
  Check localized shortcode and partial output, including image alt/title text
  and CTA labels. Matching source shortcodes never guarantee localization.
  Record English shared output as a separate component follow-up and disclose
  incomplete localization.

#### Final report

- Repository-wide CI `--fail-on-english-body-fallback` blocks copied English
  bodies or prose paragraphs and English-dominant bodies independently of
  unrelated legacy structure. Before review or commit resolve every blocker
  from broader `--fail-on-english-fallback` on the exact candidate bundle.
- Record strict blocker counts from terminal summaries. CSV manual-review
  rows persist even with zero blockers. Track screening findings and dispositions
  separately from blockers.
- Distinguish structural automation from native-speaker review. Translation
  alone never establishes a fresh technical fact-check of English.

## Commit and Integrate Reviewed Bundles

### Authorized solo article refreshes

- An active request or saved task authorizing a solo refresh of existing
  published articles and local commits supplies standing approval for routine
  edits and integration. Complete the refresh without asking the owner to
  approve article selection, edits, verification, in-scope fixes from review
  or validation, or each local commit.
- For this scope, the solo editor may complete the source-aligned review and
  local integration after all required checks pass. Record the frozen English
  and locale hashes, primary sources, preservation checks, strict checker
  result, and targeted renders of every changed locale. Report the verdict as
  self-review. An explicitly required independent review, assigned reviewer,
  or separate review gate still applies.
- A failed check blocks integration. Fix the issue within scope and rerun the
  failed check and any other checks affected by the fix. Move to another
  eligible bundle if the issue persists. Exclude reserved or dirty bundles,
  preserve unrelated work, and keep publication authorization separate.

### Validate scope and whitespace

- Before copying or staging a completed bundle, derive non-English codes in
  the validation script from `config/_default/config.toml`. Compare exact
  source, candidate and destination code sets. Stop for missing or extra
  paths. Never hand-type locales for copying or `git add`. Long lists hide
  omissions even when leakage checks report them.
- In sparse commit checkouts run `git sparse-checkout add -- <bundle>` for
  the approved article before copying. Confirm a clean checkout and full
  configured file set on disk. Successful `git show` reads commit objects
  even for absent worktree paths.
- Before freezing, clear spaces and tabs from blank lines. Remove extra
  terminal blank lines in new files. For Markdown hard breaks use a backslash
  immediately before newline. Goldmark also accepts two trailing spaces,
  but backslashes keep `git diff --check` clean. Verify preserved rendered
  breaks in the changed candidate.
- After approval, **any edit** requires preserving the snapshot, creating
  a new versioned candidate with a new frozen manifest and repeating the
  applicable review on the exact new hashes before commit. This includes
  whitespace from `git diff --cached --check`.

### Serialize shared Git operations

After the applicable review and coordinator validation, create one local
commit per article containing only the reviewed files in its bundle. Obtain
assigned peer approval outside the authorized solo scope above.

- Ask other shared-index writers to pause Git writes before staging. If they
  cannot pause, defer until they finish. Never amend if another writer
  might have staged files.
- Keep staging, scope verification and `git commit` in one serialized transaction.
  Stage explicit reviewed paths for one bundle. Run `git diff --cached --check`
  and inspect `git diff --cached --name-only`. Reject any checker, rule, test,
  other article or unrelated path.
- Others might stage files between verification and commit. After intervening
  Git activity or index locks, recheck `HEAD` and every staged path.
- For mixed commits record hash and exact paths. Restore the prior commit
  while preserving all working files. Validate each frozen scope before
  separate commits.

#### Separate index

For scoped `GIT_INDEX_FILE` commits, record shared staged paths first.
After commit update only committed bundle paths from the worktree in the
shared index with `git add -- <exact paths>`. Verify their absence from
`git diff --cached --name-only` and unchanged unrelated staging. Never
reset the entire shared index.

### Local integration and publication

- Merge approved bundles into the existing local `master` or `main` checkout
  on the user's schedule. Parallel campaigns sometimes require waiting for
  every active batch before syncing. Preserve unrelated work and avoid new
  worktrees when the existing main checkout works.
- Push only with explicit user authorization to the requested remote branch.
  Local commits and merges grant no publication rights. Obtain separate
  approvals for publishing and deployment.
