# Article Translation Coverage

Use [sos-translate-articles](../.agents/skills/sos-translate-articles/SKILL.md)
when adding locales, repairing translations, syncing an English revision, or
auditing article bundles. Use
[sos-site-localization](../.agents/skills/sos-site-localization/SKILL.md) when
the translated text belongs to a shared menu, control, or status message.
Use [sos-translation-quality-review](../.agents/skills/sos-translation-quality-review/SKILL.md)
for an independent review of a specific English and locale snapshot.

## Finish English Before Translating

- For a new article or an English revision, finish and review `index.en.md`
  before starting any locale edits. Verify claims, links, structure, examples,
  and media references. Record the SHA-256 of the reviewed English source and
  use that exact file for every translation.
- If English changes after translation starts, pause the locale work and
  review and record the new source hash. Sync every affected configured locale
  to the new revision and repeat the source-aligned checks.

## Select Pages From Traffic Evidence

- Record the Ahrefs report target, displayed date, location scope, sorting, and
  row limit before selecting articles. Organic traffic estimates differ from
  measured visitor counts and from dashboard summaries.
- Include language subdomains. Group ranking URLs by article bundle before
  counting translation work. Normalize trailing slashes and `www` variants.
- Resolve older URL spellings against source files, explicit slugs, and aliases.
  For example, the operating-systems comparison bundle contains commas which
  are absent from its ranking URL.
- Separate article content from calculators and section listings. Keep the
  ranking evidence and validation output outside committed content.

## Derive Coverage From Configuration

- Apply [rule 04](04-article-front-matter-and-media.md#front-matter) when
  localizing `tags` and `genre`. Use `C Sharp` in both fields so Hugo emits
  paths Netlify accepts. Check the generated paths with the affected locale's
  CI configuration after changing taxonomy values.
- Read language keys from `[languages.<code>]` in
  `config/_default/config.toml`. Do not use existing filenames as the supported
  language list.
- Store each translation as `index.<code>.md` beside `index.en.md` in the same
  leaf bundle. Preserve the bundle path and routing metadata.
- When revising an article, apply the changed claims and citations to every
  configured locale. Compare the configured language keys with the sibling
  files and report any missing edition before claiming full coverage.
- Discover bundles recursively with `content/articles/**/index.en.md`; nested
  article bundles exist. Parse front matter and exclude `draft: true` sources
  from published-coverage totals. A one-level glob or an unfiltered source count
  can miss bundles or count drafts as published.
- Check existing files for valid YAML, published status, nonempty translated
  bodies, and missing sections. File existence alone does not establish coverage.
- Preserve an existing `<!--more-->` summary divider as an exact standalone
  marker at the corresponding point in the translation. A translated comment,
  changed case, or added spaces inside the marker bypasses Hugo's manual summary.
- Before recording bundle claims, run the strict English-fallback and structure
  checker on each selected bundle. Record absent locale files separately from
  present but incomplete files, and assign repairs for both sets. A present
  `index.<locale>.md` with source-structure or reader-facing English findings
  remains incomplete until repaired and rechecked; do not dispatch only the
  absent locales when existing files in the bundle also fail.
- The translation checker skips English sources with `draft: true`, even when
  given their exact bundle path. Validate a draft bundle in a temporary copy by
  changing only `draft` to `false` in the copy. Confirm the summary counts the
  copied bundle, and keep the original draft flags intact.
- For a user-authorized missing-only task that explicitly says to preserve
  existing translations, add only absent locale files even when existing
  translations have known findings. Copy existing files byte-for-byte into the
  candidate, record and verify their baseline hashes, and do not repair them.
  Run strict checks on the exact candidate and report inherited findings by
  locale separately. Every new locale must pass its own source-aligned review
  and blocking checks before approval. Do not describe the bundle as fully
  translated or clear existing findings from the final audit.
- Read every active batch claim registry referenced by the progress ledger,
  including `reserved`, `holds`, `excluded`, and equivalent maps in external
  files. Treat a held bundle as unavailable even when no author owns it. A clean
  worktree path and an absent candidate directory do not prove availability.
  Before dispatch, verify every selected bundle is absent from all active
  reserved and held sets. If a cross-run collision appears after dispatch, stop
  the affected writers, preserve their candidate files, record the collision,
  and reselect only after a fresh ownership audit finds enough eligible bundles.
- Before dispatching a bundle, compute its English source hash from the current
  checkout and compare it with the recorded claim. Give the same verified hash
  to the writer. If a writer reports a mismatch, stop before copying or editing
  candidate files, then reconcile the claim and current source hash.
- In every writer reactivation or review follow-up, repeat the batch ID, exact
  bundle path, source hash, and allowed candidate root. Do not rely on prior
  conversational context to distinguish related article bundles.
- Before writing each locale file, resolve its destination from the active claim
  and confirm the candidate's `index.en.md` hash matches that claim. Do not reuse
  a locale path from another article when switching between candidate bundles.
- Immediately before each batch dispatch, refresh the live agent list, Git status,
  and progress ledger. Exclude every active claim and modified bundle, even when
  another coordinator appended it during selection. Choose the next unused batch
  identifier from the latest ledger. Record all bundle paths and full 64-character
  source hashes together before spawning any writer, then verify those exact hashes
  and paths one final time. A unique batch number does not replace unique bundle
  ownership.
- When a translation goal fixes the writer count and reviewer rotation, keep all
  authoring and peer-review work within those assigned agents. Do not spawn nested
  writers, reviewers, or audit helpers. If an assigned agent starts a nested task,
  stop it before it reads or edits candidate files, then have the assigned agent
  complete its own role and report.
- Before dispatching a peer review, map the claim ID to its reviewer in the
  recorded rotation and verify both the reviewer and frozen bundle path. A report
  from the wrong assigned reviewer is supplemental and does not satisfy approval.
  Read the manifest at that exact path immediately before dispatch, compute its
  current hash, and compare it with the claim record. Never reuse a digest from a
  prior batch. Stop and reconcile any mismatch before the reviewer reads content.
- Before forwarding or applying peer-review findings, verify the report names
  the assigned bundle and its English source hash. Compare each cited phrase
  with that exact source; quarantine findings about another article instead of
  applying them to the current candidate.
- Treat a frozen candidate directory as immutable once its manifest is written.
  For any correction, copy the snapshot to a new versioned candidate directory,
  preserve the earlier files and manifest, then create a new manifest. Frozen files
  can carry read-only permissions; make only the new copy writable before editing.
  Reviewers
  must verify the manifest before and after review; stop and report a hash
  mismatch instead of reading a candidate that the author is still changing.
  Wait for the reviewer to finish and provide the final report's SHA-256 before
  pinning the verdict or using the report as revision evidence. Compare the
  complete final file with the supplied digest, then preserve that version.
- Pin only immutable supporting evidence in a frozen manifest. If the evidence
  includes an ownership claim, copy the bundle's claim and base commit into a
  separate read-only receipt inside the snapshot. Verify its digest and compare
  its writer, reviewer, source hash, and scope with the live registry. Never pin
  the live shared registry itself. An unrelated claim update changes its hash.
- When running the strict checker on a frozen snapshot, pass the manifest's
  exact bundle directory containing `index.en.md`, not the outer snapshot
  directory. The outer directory fails the checker's article-path preflight and
  provides no validation evidence. If the checker script comes from a separate
  checkout, pass the candidate's absolute `index.en.md` path: relative paths are
  resolved against the checker's repository root, not the active workspace.
- Run the exact-snapshot checker with the matching release configuration and
  complete published article tree at the checker's repository root. Passing an
  absolute candidate path only locates the candidate. A scratch or sparse
  checker root that omits localized destination bundles suppresses copied
  internal link-label checks. Use the full release checkout as the checker
  context, or link its configuration and content into an isolated copy of
  the approved checker. Confirm a known copied link label is detected on
  the baseline before using the candidate result.
- Read the actual manifest schema before validating it. Snapshot authors may
  name the English source hash `source_sha256`, `english_source_sha256`, or
  `source_english_sha256`; verify the declared path and hash instead of assuming
  one field name or treating an absent guessed key as source drift.
  Before marking a snapshot frozen or sending it for review, verify that
  `snapshot_path` resolves to the candidate directory, the manifest marks the
  snapshot frozen, and a recomputed content digest matches the manifest's exact
  file set. A copied manifest from another batch does not freeze the current
  directory.
- Record the complete locale delta from the live baseline and the assigned
  reviewer in each frozen manifest. Record any delta from the previous
  candidate in a separate field. Ask the reviewer to check every locale
  changed from the live baseline.
- Before assigning remaining locales in an unfinished candidate, enumerate its
  actual `index.<code>.md` files and verify their hashes against the candidate
  records. Derive the missing-code set from Hugo's configured locales minus the
  verified files. Do not infer missing locales from a stale ledger or summary.
- Compare section structure against English. A translation with far fewer
  headings needs inspection for an older or incomplete source revision.
- If a structure mismatch traces to malformed source Markdown, compare the
  intended structure with every configured locale. A missing space after a
  list marker, for example, can turn a list item into plain text. When the
  repair scope permits a source correction, fix the marker in the source
  and affected locales while preserving their wording. Record both source
  hashes, rerun strict checks across the full bundle, and obtain fresh
  review of the corrected snapshot.
- Treat a heading-count or heading-level mismatch as a blocking completeness
  defect. The strict leakage gate blocks `markdown_heading_levels_mismatch`;
  do not approve a locale until every source section has a translated
  counterpart, even when the existing prose is fluent and the locale file
  exists.
- Use script-aware checks for completeness. Whitespace word counts undercount
  Chinese and Japanese; compare sections, lists, links, and reader-facing
  content against the source before marking a file incomplete or complete.
- When work is split into language batches, derive the complete language list
  again before the final audit. Do not treat a completed batch as full bundle
  coverage. Include every configured code, including `pl` when present.
- When a goal supplies a locale priority, process missing and incomplete
  locales in that order before the remaining configured locales. Record the
  next locale from the priority list at each checkpoint.

## Preserve Source Meaning and Structure

- Translate the full body and reader-facing metadata, including image alt text
  and captions. Keep technical names accurate and use Gurmukhi for Punjabi.
- Run strict checks with `--cover-metadata-base <review-base>` on changed bundles.
  The check catches newly missing source-backed `coverAlt` and `coverCaption`
  fields in changed or new locale files. Unchanged legacy gaps stay in the
  repair queue. Describe the locale's actual cover when it uses different art.
  Run the temporary candidate check without this option. Use it after
  integration on the canonical repository bundle, where the checker resolves
  each path against the Git baseline.
- Translate reader-facing `genre` and `tags` values while preserving array order
  and count. Retain product names, model identifiers, and other proper nouns where
  translation would change the reference. Screen every identical source tag and
  genre value, including single-word values, in inline and block-style YAML lists
  for manual review. Translate reader-facing taxonomy terms and record any
  proper-name exception. Preserve the source tag and genre counts. The strict
  gate blocks `taxonomy_count_mismatch`; inspect the report's source/target
  counts, then compare value order manually because translations change values.
  A clean strict fallback scan still does not approve taxonomy: compare every
  tag and genre against the source, translate generic English values, preserve
  canonical product names and acronyms, and verify order and count before review.
- The strict checker also flags a complete source-identical tag array when it
  contains two or more distinct reviewed English descriptors. Localize the
  generic tags, preserve canonical names and acronyms, and rerun the strict
  checker on the exact candidate before review.
- Matching taxonomy counts do not prove meaning. Compare each translated `genre`
  and `tag` with its exact English source value; do not substitute categories
  borrowed from another article or topic.
- Do not translate a brand name into a common noun in titles, prose, or taxonomy.
  Keep names such as Brave, Epic, Puffin, and Waterfox intact, and translate only
  the generic descriptor around the name.
- In fenced formulas and text blocks, translate explanatory labels such as
  `layers`, `KV heads`, `dimensions`, and `bytes`. Preserve the numeric values,
  operators, and fixed identifiers such as `K` and `V`; a code or text fence does
  not make reader-facing labels exempt from localization.
- In glossary entries, retain the acronym as the fixed key and translate its
  reader-facing expansion. Do not leave the source English expansion as the
  only explanation. Keep the English wording alongside the localized expansion
  only when readers need the canonical phrase to identify the acronym.
  Localize ordinary glossary term keys, such as “firewall,” when the target
  language has a conventional term. Preserve fixed acronym keys such as `ACL`,
  `CI/CD`, and `QR Code`.
- Apply the same rule to acronym expansions in ordinary article prose. Keep the
  acronym, but translate reader-facing expansions such as “software as a
  service” unless the English wording is a formal product name or exact UI label.
  Do not leave a standard expansion in English only because the acronym is
  familiar to the target audience.
- Check false friends that change evidence-handling meaning. For example,
  “unredacted evidence” means sensitive details remain present, not that evidence
  is unedited or unremediated. Keep such evidence only in the approved private
  location.
- Preserve the distinction between a radio transmission being detectable over
  the air and its payload being unencrypted. Do not translate “broadcast into
  the open air” as French `en clair` or German `unverschlüsselt`; those phrases
  assert cleartext or missing encryption, which the source may not claim.
- Translate security terms by their established meaning, not by a literal
  cognate. In Catalan, do not render phishing as `pesca` alone; retain
  `phishing` or use a recognized descriptive phrase, and confirm the wording
  still refers to credential theft or impersonation attacks.
- Preserve the established programming-security meaning of common terms:
  `hard-coded credentials` means credentials embedded directly in source code,
  not credentials that are difficult to encode; `input sanitization` means
  validating and cleaning input or output, not physical disinfection or
  removal; and `data leakage` means unauthorized exposure, not data loss.
  Translate `code injection` with the target language's established term and
  preserve its meaning. When review finds one of these semantic errors, search
  the entire locale file for related prose and taxonomy, correct each occurrence,
  and recheck the full bundle.
- Translate common English technical terms when the target language has a clear
  reader-facing equivalent. In Italian prose and table labels, use
  `velocità di trasferimento` for `throughput` and `integrato`,
  `tutto-in-uno`, or `con funzioni integrate` for `all-in-one`. Keep the English
  only for an exact UI label or formal product name.
- In Italian, `password` is a standard security loanword. Phrases such as
  `gestore di password` are localized when surrounding grammar is Italian;
  retain the strict fallback finding only for an otherwise copied English label.
- In Hindi, translate password-manager `vault` consistently as
  `पासवर्ड मैनेजर का सुरक्षित भंडार`. Search the whole locale file for every
  occurrence instead of repairing only the flagged paragraph.
- Use the established target-language acronym for laws and regulatory regimes.
  In French, use `RGPD` for `GDPR`; introduce `GDPR` once in parentheses only
  when the English acronym helps identify sources, then use `RGPD` consistently
  in reader-facing metadata and prose.
- Preserve publication dates, URLs, resource paths, code blocks, inline commands,
  shortcode names, and nontext shortcode parameters. Set `lastmod` when writing
  a new or refreshed translation. For a batch refresh, update and verify
  `lastmod` in every changed locale file. Existing translations can carry
  different older dates, so verify the complete changed-file set instead of
  replacing only one known date value. The leakage checker's `read_page()` helper
  omits `lastmod`; inspect raw front matter or parse the YAML directly when
  verifying translation dates.
- Check that `lastmod` appears only in front matter. A duplicate metadata line
  after the closing front-matter delimiter renders as article prose and can
  escape the translation fallback checker. Compare the full body tail of each
  source and new locale before freezing, and remove metadata-only lines from
  translated bodies without changing the source unless source editing is in scope.
  Match the standalone date line outside fences even when its date differs from
  the YAML value. Goldmark can treat the line as an extra row after a table.
  Compare rendered output and verify the removal preserves every real table row
  and the original front matter.
- When a script transforms translated prose, operate on the parsed body and keep
  front matter intact. Afterward, reparse every changed file and verify required
  metadata, taxonomy counts, and `lastmod` before freezing.
- In fenced examples, preserve executable syntax, commands, identifiers, and
  literal output. Translate natural-language comments and reader instructions
  inside the fence, including lines such as `# Build and flash for Atom Lite`.
  Preserve command boundaries and line count. Do not merge adjacent commands
  into one line; compare each translated executable block line by line with its
  source before freezing the bundle.
  In configuration examples, preserve section headers, field names, directive
  keys, and their order exactly. For systemd units, retain headers such as
  `[Unit]` and keys such as `Description`; translate only reader-facing values
  when the example allows localization. Compare the full configuration shape
  against the English source and run a format-specific validator when available.
  Translate reader-facing strings returned by examples, including short
  greetings such as `Hello,`. Check `return` values as well as `print` and log
  calls. The strict leakage gate blocks unchanged source-matched short greetings
  in code output.
  Localize unchanged natural-language sample inputs in code, such as a YAML
  `user_input: "Hello! This is a string with non-alphanumeric characters."`
  value. Keep the key and example logic unchanged, and translate only the
  sample data when it serves as reader-facing prose. The strict gate screens
  source-matched English sentences in quoted YAML scalar values.
  Treat comment markers as code syntax, not as proof that the words after them
  are fixed technical text. Compare each reader-facing comment with its source
  counterpart and inspect code-prose fallback findings before freezing a
  candidate.
- Before broad phrase replacements, protect or recheck fixed asset paths such as
  `cover`. Replacing a translated term can also mutate a lowercase filename.
  Compare every fixed path with the English source after edits.
- Protect code and markup before automated translation. Validate the exact
  placeholder counts before restoring the protected source text. Restore symbolic
  placeholders by exact token match. When names share prefixes, replace longer tokens
  first or use a token-aware mapping. For example, restore `@academy_home` before
  `@academy`, then compare restored ordered URL targets with the source.
- Use exact phrase or word-boundary substitutions for terminology. Do not
  replace substrings inside other words. For example, matching `laybooks` inside
  `playbooks` changes the correct technical term.
- Protect Markdown link destinations before running any phrase-replacement
  script. A terminology match inside a URL path, query, or anchor is part of the
  destination, not reader-facing prose. After restoring translated labels,
  compare every ordered URL target and its source-aligned sentence with English.
- Require all translation segments to return. Reject truncation, missing keys,
  missing headings, and altered table structure. Never substitute English text
  for a failed translation.
- Never copy or rename `index.en.md` into a locale filename as a placeholder,
  and never keep a partially translated file when a translation call fails.
  Write generated translations to a temporary path first. Before moving one into
  the content bundle, verify that its title, opening, and every reader-facing
  section contain target-language prose. If any segment is missing or still
  source English, leave that locale marked incomplete in the work report and
  do not create or approve its locale file.
  Treat a locale filename as a claim that the file contains a complete
  translation, not as an in-progress marker. Keep drafts and failed or
  incomplete candidates outside `content/articles/`. Before adding or replacing
  a locale file, screen the temporary candidate against the English source for
  copied paragraphs, sentences, spans, metadata, and English-dominant prose.
  Manually inspect every finding. If the candidate still contains untranslated
  reader-facing English, do not move it into the bundle; report the locale as
  missing until the complete translation passes this gate.
  Compare normalized article bodies for an exact English copy even when front
  matter differs. Inspect short paragraphs individually, since English-only
  sections can evade long-paragraph thresholds. A locale extension marks final
  translated content, never a placeholder or progress state.
  Treat `tools/check_translation_english_leakage.py --fail-on-english-fallback`
  as a blocking gate on the temporary candidate bundle before moving it into
  `content/articles/`, and run it again against the in-tree bundle before peer
  review or commit. A nonzero result means the locale file stays outside the
  article bundle until each high-confidence English fallback is translated and
  the gate passes. Review all other checker findings manually, since copied
  headings, labels, code examples, and citation titles can be valid exceptions
  or reader-facing English that still needs translation. Record unresolved
  findings in the external batch report; do not treat a translated body as
  approval for untranslated reader-facing sections.
  Translate descriptive bullet and numbered-list items, including framework
  summaries in unlabeled or `text` fences, not only headings and paragraphs.
  The strict checker blocks exact source-matched English list items that contain
  reader-facing prose; inspect short items and proper-name lists manually. Keep
  untranslated list sections outside the article bundle until translated and
  rechecked.
  The checker's `--all` option scans published bundles under `content/articles/`
  only. To audit frozen or temporary snapshots under `.translation-work/` or
  `/private/tmp`, pass each exact candidate bundle directory as a positional
  path. Do not report a candidate audit from `--all` alone.
  Keep the canonical article slug as the candidate bundle directory name.
  Article-specific checks use this name. For example, the ATS Resume Improver
  checker preserves the filter's exact English teaching examples only when the
  source file sits under `ats-resume-improver-ai-powered-resume-optimizer`.
  Put candidate versions above the bundle directory and rerun the exact scan.
  In the batch ledger, count a locale as complete only after checking the exact
  candidate file with the strict gate and reading its reader-facing sections.
  A filename, front matter, writer coverage claim, or translated opening does
  not establish completion. If a locale file contains English placeholder
  sections, keep the locale marked missing until the full translation passes
  the candidate gate.
  The English-dominant title screen blocks descriptive English titles that
  differ from the source title. An unchanged source title stays a manual-review
  finding because official product or publication names can remain in English.
  For adjacent Markdown links, translate the reader-facing connector even
  when both labels are fixed product or publication names. The strict gate
  checks exact English connectors, including `or the`, between the same
  ordered destinations in English and the locale. The gate excludes fenced
  code, inline code, HTML comments, and unmatched destinations from this
  source-aligned check.
  Review title, description, tags, alt text, and captions against the source. For
  acronym expansions, strict mode blocks unchanged lowercase expansions in
  reader prose, including lists and blockquotes, when the target adds no
  localized explanation. The broader checker queues bilingual expansions and
  title-case expansions for manual review. Script detection does not establish
  meaning: phonetic transliteration of English words does not count as a
  localized expansion. Keep the canonical acronym key and require a target-
  language gloss. For every queued expansion, the peer reviewer must compare
  the localized words with the source meaning and record a disposition. This
  review catches untranslated expansions even when the strict checker cannot
  distinguish transliteration from translation.
  For non-Latin locales, the leakage checker reports exact English phrases
  copied from the English source inside localized prose. Review every reported
  phrase for product names, identifiers, or legitimate loanwords. Strict mode
  blocks a locale when 20 or more distinct source-matched phrases remain; this
  catches heavily code-mixed files that paragraph-level language detection
  misses. Translate reader-facing phrases, then rerun the strict checker and
  inspect the remaining phrase report manually.
  Keep product names such as `OneDrive` and `eDiscovery` intact and translate
  generic terms such as `delegation` and `hold` in prose and figure alt text.
  A product name does not make an adjoining generic phrase an official label.
  Verify exact interface labels against the product documentation before
  retaining English. Check each taxonomy value independently: the strict
  checker also blocks an unchanged `online scams` tag within a translated list.
  For German, Dutch, and Portuguese bilingual expansions, the checker uses
  locale markers, including recognized compound stems, to decide whether added
  wording enters manual review. An unrecognized suffix does not clear a strict
  finding. Add a marker only after confirming the term against a native-language
  source and adding a regression test. Review every queued expansion for meaning.
  For each locale, include a source-aligned review record for the title,
  description, opening, every section, and every reader-facing example or
  caption. Within each section, map every source prose paragraph to a translated
  paragraph or an explicitly justified structural equivalent. Heading, list,
  table, and link counts do not prove ordinary narrative paragraphs are complete.
  Source-alignment CSV cells can contain quoted newlines. Count logical records
  with a CSV parser, not physical lines or `wc -l`.
  The peer reviewer must verify each mapping against the frozen file hashes.
  Keep the locale incomplete until all reader-facing prose is in the
  target language or a specific retained English term is documented as a
  proper name, official source title, fixed identifier, command, or literal
  value. A filename, `lastmod`, script ratio, or clean strict-checker result
  alone never establishes translated coverage.
  During that review, compare every title, subtitle, description, table header,
  table label, and link anchor, including external links and bibliography
  references, with its English source and target-language meaning. Generic labels
  such as `Link`, `Model A`, `Total certifications`, `with
  fallback`, and `Plug-and-play` are reader-facing text, not model names or
  technical identifiers.
  In Snyk references, keep the product name `Snyk` and translate generic
  descriptors such as `Open Source Security Platform`; do not carry over the
  full English link label just because it starts with a brand name.
  Translate descriptive link anchors such as `TLS RFC`; preserve the RFC URL
  and the TLS acronym.
  Translate them even when surrounding table rows are localized. Treat an exact
  English label in a locale file as a blocker unless the reviewer documents why
  the literal English is required. Record the source and target wording in the
  review ledger, then rerun the strict fallback screen after corrections.
  For reference links, preserve an English label as an official title only
  after checking that the destination uses that exact title. Localize
  author-written descriptions while retaining the organization or product name.
  Apply the same check to genre and tag values. The strict checker blocks exact
  carryovers for reviewed generic labels such as `ad-blocking`, `cross-platform`,
  `data privacy`, `internet privacy`, `open-source`, `python interpreter`, and
  `python security documentation`.
  Preserve exact taxonomy text only for verified product names, acronyms, or
  accepted target-language loanwords, and record the locale-specific reason.
  When the English tags include `Chocolatey`, preserve the exact source tags
  `Chocolatey`, `Puppet`, `Chef`, `Ansible`, and `DoD STIG` wherever present.
  The strict checker detects missing canonical tags in this context.
  Translate reader-facing `description`, `caption`, and `alt` values in shortcode
  arguments, plus author-written `title` labels. Preserve official video titles,
  IDs, argument keys, and fixed parameter values.
  The leakage checker treats an unchanged multiword shortcode description,
  caption, or alt value as a blocking English fallback. Compare translated titles
  and other reader-facing values against the source to catch partial carryover.
  The checker accepts Dutch `Home Assistant-hub` for the exact English figure
  alt `Home Assistant Hub`. Translate generic descriptions in other figure fields.
  When the source uses `youtube enable="true"`, preserve the literal key and
  value in every locale. Render the edited shortcodes with
  `privacy.youtube.disable = true`. Check the expected player ID, localized
  accessible title, and matching VideoObject name. Hugo rejects translated
  keys containing characters it interprets as positional arguments.
  Review `high_confidence_english_title` and `english_dominant_title_review`
  separately. The strict gate blocks clear English title fallbacks. The `VS Code`
  product name is not a comparison. Comparator matches remain in the manual-review queue because
  `vs` appears in local-language titles; compare the source and target convention,
  then translate reader-facing comparison wording when needed. The title-review
  queue also includes ambiguous one-word matches; compare those with the source
  and local-language title before changing them. Do not treat product names,
  acronyms, locale stopwords, or localized cognates as English evidence by
  themselves.
- Preserve existing unrelated edits. Before replacing an older translation,
  compare its current hash with the hash recorded during inspection.

## Keep the English-Fallback Gate Runnable

- Run the focused regression suite from the repository root with
  `python3 tools/test_translation_english_leakage.py`. Do not invoke it as
  `python3 -m unittest tools.test_translation_english_leakage`: the test imports
  the checker as a top-level module, so that package-style invocation fails
  before tests run.
- The full `tools/check_translation_english_leakage.py --all` scan takes longer
  than 10 minutes on the current article corpus. Set
  `.github/workflows/translation-english-fallback.yml` to a timeout of at least
  30 minutes so the checker finishes. Confirm the CSV is complete and inspect
  high-confidence prose findings before treating a run as a pass. The mixed-
  phrase scan must tokenize each line once and validate word gaps from token
  offsets. Do not compile a new regular expression for every phrase window.
  Pass raw Markdown to the checker; do not pre-clean it and then let the checker
  clean it again. The `--all` summary counts only sources accepted by the same
  `read_page` and `published` filter used for auditing; keep a draft fixture in
  the regression suite when changing that count.
- Preserve standalone fixed names in first-party link labels, including bold
  `Ansible`, `PowerShell`, and `Python` when the destination article covers that
  exact subject. Translate descriptive wording around the name. German
  `Setup` is an accepted technical loanword in a translated label. The checker
  still flags copied descriptive phrases on those links.
- The table-cell checker exempts exact fixed names such as `Azure`,
  `Server 2019`, and the Cisco feature `AMP for Networks`. Keep these names
  when the source identifies the corresponding product or feature. Translate
  surrounding headings and prose. A standalone `model` is established in
  Catalan, Dutch, Polish, and Romanian tables; localize longer descriptive cells
  such as `Model A` and `Fortinet Score`. The exact French header
  `Description` is valid. Localize longer English labels such as
  `Service Description`.
  In the OpenRouter routing example, keep endpoint IDs `A` and `B` in the table
  and formulas. The checker exempts those IDs only in a table with the
  `Illustrative endpoint` source header. A standalone `A` elsewhere remains a
  table-cell finding.
- Preserve exact figure alt values that contain only the fixed names
  `OnlyKey FIDO2 U2F` and `Yubico YubiKey 5 Series`. Translate surrounding
  reader-facing descriptors such as `Security Key` and keep the model and
  protocol identifiers. The exception applies only to those complete figure
  alt values.
- Add a confirmed generic English phrase to the strict fallback checker only
  with a narrow regression fixture. For example, `GPS wardriving` is a
  reader-facing capability description. Localize it while preserving fixed
  identifiers such as GPS, Wi-Fi, and product names.
  In Chinese, translate the generic noun `workforce` in both prose and
  reader-facing metadata. Retain the complete capitalized official name in
  references to programs such as the DoD Cyberspace Workforce Framework.
  In Arabic, localize `tokens-per-second` and `draft-token` when they
  describe measurements or settings in reader-facing prose. Preserve literal
  identifiers in code and URL paths.
- When a script splits a Markdown file on `---`, validate the split parts before
  writing. With Python `text.split('---', 2)`, part 0 is the prefix before the
  opening delimiter, part 1 is front matter, and part 2 is the body. Assert the
  front matter contains expected keys and validate the complete output in memory
  before writing any file.
- Keep Markdown body line indexes relative to the body returned by the split.
  Do not apply a body line number to the whole file, since front matter shifts
  the target. Before a batch edit, assert each intended phrase occurs once and
  inspect the rewritten lines before writing.
- For multi-line repairs, do not reuse numeric indexes from a different source
  or target revision. Anchor edits to verified section boundaries, then compare
  the full heading, list, link, and code-fence sequences before accepting the
  write. If a repair overwrites neighboring prose, restore the affected section
  from the source-aligned translation and rerun the complete bundle checks.
- When a script edits article bodies after front matter, locate the closing
  `---` delimiter in the current file instead of calculating a body offset from
  rebuilt front matter or an earlier revision. Assert the expected section anchor
  before replacing text, then compare paragraph and Markdown structure counts.
  Keep edits in the isolated candidate. If a write overwrites neighboring prose,
  restore the affected locale from its recorded pre-edit snapshot before
  reapplying the anchored repair and rerunning the complete bundle checks.
  When only front matter is damaged, restore the intended translated body from
  the pre-edit recovery snapshot and reattach the verified seed front matter.
  Do not replace the whole candidate with its seed file when valid body repairs
  would be lost.
- When inserting a missing source section into an existing translation, do not
  search for the English heading text as an insertion anchor. Locate the
  corresponding localized heading or a verified structural boundary in each
  locale, then compare the complete ordered heading sequence with English to
  confirm the section was inserted exactly once.
- Before restoring a suspected missing sentence, align the source and translated
  segments and check whether the meaning already appears in translated wording.
  Do not use absence of one proposed translated sentence as proof that the source
  meaning is missing. Insert only the omitted idea or qualifier, then review the
  complete translated paragraph for repeated claims.
- When restoring omitted content, compare ordered source and translation links,
  tables, and shortcode sequences before and after insertion. Reuse existing
  references; remove duplicated related-link tables or reference entries, then
  verify every source target appears exactly once in the expected order.
- Validate translated tables by row/column shape and divider structure, not
  literal cell-text equality. Cell text is expected to differ after translation.

## Validate the Result

- Check internal destinations on the target language domain. When a lesson exists
  only in English, use its verified absolute English URL in the source and
  translations. Label the destination language in translated link text. Inspect
  the rendered link because a relative path resolves on the locale subdomain.
- Parse every changed file's YAML and compare nontranslated metadata with its
  source. Compare code, link targets, shortcode parameters, and heading levels.
- Check bold and italic markup against the English source. Compare emphasis
  placement and verify paired markers line by line. A matching total marker
  count can still hide an unpaired delimiter in a translated line.
  Keep whitespace outside the emphasis delimiters. Goldmark leaves `** label**`
  and `**label **` literal when the space prevents the delimiter from opening
  or closing the span. Verify the corrected `<strong>` span in Hugo output.
  Do not count rendered thematic breaks as emphasis. Hugo renders a standalone
  `__` line as visible text. When the source and translations share a malformed
  separator, correct each affected edition to `___`. Compare paired body renders
  and confirm each literal paragraph becomes one `<hr>` without changing
  surrounding prose or markup.
- Treat source-level marker counts as insufficient. After rendering each changed
  locale, inspect the generated article prose outside `pre` and `code` elements
  for literal Markdown emphasis delimiters: `*`, `**`, and `__`. Valid emphasis
  renders as `<em>` or `<strong>` and leaves no delimiters in prose. Treat
  unescaped delimiters as a failed render check until reviewed and fixed. Review
  intentional escaped literal asterisks separately. Compare the rendered
  `<strong>` and `<em>` spans within the article body with the source meaning,
  excluding theme-generated translation/edit controls, then record this check
  per locale in the review report. Inspect the complete rendered body for each
  changed locale, including paragraphs outside the edited lines. When generated
  HTML exposes literal markers, find the matching passage in the pinned Markdown.
  Report the rendered HTML line and the pinned Markdown line. Verify the Markdown
  line before editing and record the disposition of each remaining marker.
- Inspect emphasis boundaries in the target script. Do not split a word, compound,
  grammatical particle, or grapheme cluster with Markdown markers. Never place
  delimiters between a base character and its combining marks. Compare every
  emphasis span with the source meaning; matching marker counts alone do not
  establish matching emphasis. Keep bold spans focused on a scannable term or
  phrase rather than a long sentence. Review Japanese and Chinese boundaries
  manually; the automated split-word check skips those scripts because they do
  not use spaces between words.
  Ignore the leading unordered-list marker when pairing emphasis delimiters
  for the Japanese particle check. Verify linked and adjacent bold terms in
  rendered prose before treating the finding as an emphasized particle.
- Goldmark sometimes prints literal `**` when Japanese prose touches a bold
  span around inline code or ending in a closing parenthesis. Check both
  delimiters. If a space after the closing marker leaves the opening marker
  literal, place a half-width space before the opening marker too, or rephrase
  the sentence. Keep particles outside the strong span. For a quoted name,
  put Japanese quotation marks outside the bold delimiters, as in
  `「**Negativo17**」`. Check the exact article with pinned Hugo and confirm
  the intended `<strong>` span renders.
- In Arabic prose, a conjunction attached directly to bolded inline code can
  leave visible `**` markers. Rephrase the surrounding words to put a space
  before the opening delimiter while keeping the conjunction with an Arabic
  word. Preserve the command and its emphasis. Verify the pinned Hugo output
  contains `<strong><code>…</code></strong>` and rerun the strict checker.
- Do not align emphasis by applying document-wide character offsets or marker
  count substitutions. Use exact source-matched spans or parsed Markdown tokens,
  then inspect each changed sentence for duplicated text, broken words, and
  misplaced delimiters before continuing to the next section.
- When a linked label contains emphasis, keep the complete emphasis delimiters
  inside the link label, for example `[**localized label**](URL)`. Do not let
  bold markers cross the opening bracket, link label, or closing bracket. Review
  the rendered link text after translation.
- After repairing rendered emphasis, rerun the strict checker on the exact
  candidate. The checker compares Markdown strong-marker counts with the source,
  so raw HTML `<strong>` can render correctly and still fail structure checks.
  Prefer source-aligned Markdown spans, keep link boundaries intact, and check
  Japanese and Chinese punctuation in the Hugo render before freezing.
  When adjacent Japanese text leaves `**楕円曲線暗号（ECC）**です` literal in the
  CI Hugo render, place the parenthetical acronym outside the emphasis as
  `**楕円曲線暗号**（ECC）です`. Verify the rendered strong span and keep natural
  Japanese spacing.
- Preserve the distinction between multi-factor authentication and two-factor
  authentication. Translate the source term faithfully; do not reduce MFA to
  2FA or expand 2FA to MFA when the source intentionally distinguishes them.
- Translate source-attribution notes from the current article only. Before
  retaining a citation summary, compare its claim and URL with the English
  source; a note copied from another article can introduce an unrelated claim.
- Check every configured language for every selected bundle after generation.
- Treat language detection as a screening check. English product names and link
  labels distort results on short technical pages. Inspect script usage and
  surrounding prose before replacing a translation flagged by a detector.
  Translate each descriptive link label in the sentence where it appears, and
  adjust nearby articles, prepositions, case, gender, number, and word order to
  fit the translated label. Read the complete sentence after each label change;
  a translated label can still leave the sentence ungrammatical. Keep the link
  inside the source-aligned sentence or list item; preserving its target and
  order does not catch a link moved after the sentence it completes.
- Before approval, screen every reader-facing segment in each locale file for
  English-copy leakage: front matter, headings, inline link labels, paragraphs,
  table cells, list items, captions, and alt text. Compare segments with the English source and
  flag unchanged multiword prose, identical headings including short headings,
  and English word fragments left in mixed-language headings,
  or prose a language detector identifies as English. Exclude code, URLs,
  shortcode syntax, product names, and technical identifiers from automatic
  findings. Treat short heading
  matches as a manual-review queue because brands, acronyms, and cognates often
  remain unchanged. Also compare Markdown link labels by
  their unchanged target and order. Flag identical descriptive labels of two
  or more words for manual review, even when surrounding paragraph prose differs.
  The checker also flags an unchanged multiword source label embedded inside a
  longer target label. It also flags generic unchanged one-word English labels
  such as `here`, `click`, `download`, and `documentation` for manual review.
  Translate generic link wording in the target language. Retain one-word labels
  when the context confirms a proper name, fixed identifier, or established
  target-language word. German `Website`, Dutch `website`, and French
  `documentation` are accepted as complete labels in those locales. Inspect
  multiword labels in context and translate copied descriptive wording while
  retaining verified official titles, product names, and fixed identifiers.
  Review each flag in context, then translate copied reader-facing prose before
  freezing the hash snapshot.
  The Dutch link label `Twee-factor-authenticatie` correctly translates
  `Two-factor authentication`; the checker treats `factor` as a Dutch cognate
  only for this shared-word comparison. An unchanged English label still blocks.
  After the segment scan, read the complete article prose once in each target
  language against the English source. If a localized sentence repeatedly uses
  ordinary English words such as `single-user`, `trials`, `median`, `default`,
  or `monthly` where the target language has direct equivalents, treat the
  locale as incomplete and scan every section for the same code-mixing. A
  target-script ratio, a clean strict count, or translated headings does not
  establish fluent localized prose. Keep product names, acronyms, model IDs,
  and accepted technical terms only; translate generic descriptions and
  connective wording. Require the peer reviewer to perform the same whole-file
  language read and record any retained English term with a specific reason.
  Mixed-script phrase fragments inside the exact DoD titles `Office of the
  Chairman of the Joint Chiefs of Staff`, `Under Secretary of Defense for
  Personnel and Readiness`, and `Under Secretary of Defense for Intelligence
  and Security` are proper-name matches when the complete source title appears
  in the same target line. Preserve those canonical titles and translate the
  surrounding prose. The checker suppresses only fragments contained in those
  complete source-matched titles; it still flags copied prose elsewhere.
  Treat every unexplained `English_reader_heading_copy` finding as an approval
  blocker. An official English term does not make a descriptive heading
  translated: localize the heading wording and retain the acronym or fixed
  designation. Keep the full English expansion only where the initial
  definition needs it, paired with its localized explanation. Record the exact
  locale and disposition for every retained unchanged heading in the author
  report, and require the peer reviewer to check those dispositions. A zero
  `--fail-on-english-fallback` count does not clear heading findings because
  that strict gate does not block them.
  Treat `copied_english_acronym_expansion` as an approval blocker. Translate the
  glossary expansion while retaining its acronym key. A bilingual expansion is
  acceptable only when localized wording appears beside the canonical English
  phrase.
  Compare unchanged descriptive table cells directly with the source. The
  leakage checker blocks source-matched descriptive cells, including generic
  table labels such as `Split strategy` and `Layer split`; review other queued
  cells manually. Translate
  headers, method names, and explanatory labels; preserve product/model names,
  identifiers, commands, and numeric results when they are fixed data.
  Review each unchanged table-cell flag in context and record the reason
  when you preserve it as a product name, status, identifier, or fixed value.
  Treat every `English_reader_table_cell_copy` result as an approval blocker until
  you inspect the source-aligned table row. Translate copied descriptive text,
  and document the precise reason for every retained product name, status,
  identifier, or fixed value. After editing, rerun
  `tools/check_translation_english_leakage.py` on the affected article bundles
  and recheck the `copied_english_table_cells` report column before approval.
  If a product-only link is flagged because its URL contains English words,
  use a descriptive localized link label such as the product's setup guide.
  Keep the proper name and URL intact, then rerun the blocking check.
  The exact combined MCSE track cell `Cloud Platform and Infrastructure, Data
  Management and Analytics` is a historical credential-title pair. Retain the
  exact source value in that table; do not exempt either track name by itself
  or generic table wording such as `Total certifications`.
  A locale filename, nonempty body, expected-script sample, or low file-wide
  English ratio does not establish translated coverage. Before approval, inspect
  the title, description, opening, every section, and reader-facing examples in
  each locale. If any segment is still English source prose or a section has no
  translated reader-facing content, return `CHANGES REQUIRED`; do not freeze,
  commit, or integrate that locale until it is translated and re-reviewed.
  Retain English only when the exact phrase is a product or organization name,
  fixed identifier, source title, command, citation title, or literal sample
  value, and record the reason in the review report. A mixed-language paragraph
  with copied English clauses is still a translation defect.
  Compare sentence-sized segments and unchanged source spans of eight or more
  words as well as full paragraphs. A translated paragraph can still contain
  English clauses between localized text, so a low English-word ratio does not
  clear the paragraph. The checker also queues unchanged five-to-seven-word
  spans with English stopwords, including short clauses next to preserved legal
  or product names. Translate copied prose and connectors while retaining an
  official name when appropriate.
  Screen each paragraph separately for English stopword dominance as well as
  scanning the full article. A mostly translated article can hide a fully
  English paragraph in its overall ratio. Treat each paragraph-level flag as a
  manual-review item, inspect it against the English source, and translate
  reader-facing English prose before approval. Preserve named entities, fixed
  identifiers, literal data, and runtime output when context confirms them.
  The leakage checker screens paragraphs with 10 or more Latin-word tokens.
  In Arabic, Bengali, Hindi, Japanese, Punjabi, Russian, and Chinese, paragraphs
  with at least 15 Latin-word tokens use a 0.25 English-stopword ratio threshold
  regardless of nearby target-language characters. Other paragraphs under 30
  tokens use a 0.35 threshold; paragraphs with 30 or more tokens use 0.28.
  These thresholds create a review queue, not an automatic language verdict.
  For Arabic, Bengali, Hindi, Japanese, Punjabi, Russian, and Chinese, assess
  English stopword density among Latin-word tokens without letting nearby
  target-language characters suppress the flag. A translated sentence can still contain
  a copied English clause. Review flags in context and retain Latin product names
  when they are names rather than prose.
  For sentences containing inline links, compare the surrounding sentence with
  each link replaced by a neutral placeholder. This catches copied English
  prose whose remaining word count falls below the normal span threshold after
  link labels are removed. Translate the sentence around product names while
  preserving the names and their targets.
  When a source repeats a destination, preserve each link occurrence in its
  original translated sentence, list item, step, or table cell. Matching the
  total URL count and order does not prove correct placement; compare each
  occurrence with its source context so a duplicate link does not migrate to a
  different claim.
  Record which locales were screened and how each finding was resolved. File
  presence, script checks, and a detector score do not establish translated
  prose coverage.
- Inspect fenced examples separately. A `text`, `plaintext`, or `markdown`
  template, form, sample dialogue, or Markdown document remains reader-facing
  prose. The leakage checker includes these fence types and flags unchanged
  examples copied from English. It excludes
  executable and other fenced code. Translate labels and explanatory text in
  reader-facing fences while preserving placeholders and syntax. Keep structured
  evidence such as MAC/OUI records, hashes, and literal data values unchanged.
  These values are not English prose even inside a `text` fence. Exclude code,
  literal commands, and data-only examples from prose review.
  Preserve literal runtime diagnostics and expected validation output exactly.
  Translate explanatory labels or surrounding prose, but do not translate fixed
  output such as a permission error or a required `PASS:` result.
  Inspect executable fences for reader-facing comments and natural-language
  strings as well. Translate comments and example text such as a commit subject
  while preserving valid command syntax. The checker covers Azure CLI
  (`azurecli`/`azcli`) comments and common human-readable `Description`,
  `Message`, `Title`, and similar assignments in executable fences. Its strict
  gate blocks copied code prose with at least five words and English stopword
  density of 0.16 or higher. Keep literal runtime output, identifiers,
  paths, and command names unchanged. The checker screens comments and common
  output calls in shell and PowerShell (`powershell`/`pwsh` fences), Python,
  JavaScript/TypeScript, C/C++, Java, C#, Go, Rust,
  Swift, Kotlin, PHP, Lua, Scala, and Groovy. It also screens visible text and
  accessibility labels in fenced HTML, including single-word labels. Treat an
  unchanged Python module, class, or function docstring as reader-facing prose
  and translate it while preserving the code structure. The checker screens
  docstrings in parseable Python fences. Treat an
  unchanged comment or example string as a manual-review flag, not as executable
  syntax to ignore. Exempt fixed diagnostics and identifier-only values from
  translation. Review output-string findings in context, preserve fixed runtime output, and record
  the reason when retaining English text the checker flags. Do not exempt generic
  status words such as `start`, `stop`, `ready`, or `done` automatically. Review
  those strings in context because they can serve as visible instructions or labels.
  Manually inspect every human-readable value in an executable example, even
  when the value is shorter than the strict gate threshold or uses an
  unsupported file format. For example, translate a generic Packer
  `image_description` value such as `My custom image` and any prose that repeats
  it, while preserving valid JSON or HCL syntax. A passing strict scan does not
  clear short reader-facing values.
  When an example prompt names exact English words or sentences as its target,
  keep those literal strings identical in every locale and translate the
  surrounding instructions. Compare any quoted removal or matching rule with
  the corresponding text in the example; preserve order and duplicate entries.
  Keep the exact banned-word list and quoted filler-opener example in the ATS
  Resume Improver article. The mixed-phrase screen skips those literal examples
  in this bundle and still checks the same words when they appear in prose.
  Translate explanatory terms such as applicant tracking systems and context
  window while preserving the abbreviation ATS.
  An unlabeled code fence can still contain reader-facing labels or explanatory
  placeholders alongside literal data. The checker reports unchanged prose lines
  from unlabeled fences as `copied_unlabeled_fence_line`; translate those labels
  and placeholders while keeping addresses, model identifiers, and literal values.
  Numeric content does not make a line data-only: cost explanations, percentages,
  quantities, and numbered timeline phases remain reader-facing prose. Review
  these lines even when they contain currency symbols or arithmetic. Exclude only
  data-only rows, fixed output, commands, and identifiers with a specific reason.
  Arrows can connect reader-facing decision labels or instructions. Translate the
  words around an arrow; retain a line unchanged only when it is an identifier/path
  mapping or literal data, and record that reason.
  Match each code fence language to the syntax shown. For example, `#` comments
  belong in a PowerShell fence, not a `cmd` fence. A wrong fence label can hide
  comments from the language-aware leakage checker and misrepresent how commands
  run.
  Inspect YAML block scalars under `name:` and `msg:` line by line, including
  continuation lines, and translate all reader-facing text. The checker scans
  these fields but cannot establish whether their wording is appropriate. It is not a language
  parser, so manually inspect user-facing strings and markup in every other
  executable fence, including template literals, UI labels, and generated sample text.
  Compare individual lines inside `text`, `plaintext`, and `markdown` fences as well as full
  examples. A localized sample can still contain copied English field labels or
  short instructions that a whole-block comparison misses. Translate those
  lines while preserving paths, commands, placeholders, and structured values.
  Treat every unchanged reader-facing label or instruction in these fences as
  an approval blocker. Do not mark a locale complete while the checker reports
  `copied_reader_fenced_line` until each line has been translated or documented
  as fixed output or literal data.
  Apply the same blocker to `copied_unlabeled_fence_line`; translate each
  reader-facing line or record a specific reason when it is fixed output or literal data.
  Compare the ordered fence inventory with the English source before approval.
  Every reader-facing `text`, `plaintext`, or `markdown` example must appear exactly once in
  each locale and retain its field and line coverage. File presence and a clean
  leakage scan do not prove that an example was translated; omitted examples
  and shortened sections are completeness failures. Also compare ordered
  heading levels, table shapes, and ordered/unordered list item counts with the
  source. Inspect count differences to distinguish an intentional language
  format change from omitted content, and repair confirmed omissions before
  peer review.
- Keep each bold span within a single Markdown table cell. Valid aggregate
  marker counts still allow an opening delimiter in one cell and a closing
  delimiter in another. For a `markdown_cross_cell_bold_rows_mismatch`
  report, inspect the numbered table and row. Row numbering includes the
  header and separator. Validate the affected cells and rerun strict checks.
- Count valid Setext headings when comparing article structure. Underlining
  with `=` gives heading level 1 and underlining with `-` gives heading
  level 2. Treat equivalent Setext and ATX headings as the same level.
  Hugo derives a multiline Setext heading ID from its final text line.
  Verify fragment links against the rendered IDs when editing this form.
- After rendering, compare the ordered heading levels in Hugo output with the
  English page. Source checks that require whitespace after a Markdown heading
  marker can miss malformed headings such as `#はじめに`; inspect rendered
  headings so these lines do not hide a missing or misleveled section.
- Run `python3 tools/check_translation_english_leakage.py content/articles/<slug>`
  for each finished bundle. For a repository audit, use
  `python3 tools/check_translation_english_leakage.py --all --csv <report.csv>`.
  Run the checker after writing the files and again on the frozen review snapshot.
  A nonzero exit blocks approval until each finding is fixed or supported with a
  specific reason. Inspect the opening reader-facing line even when it is too
  short for paragraph-level language detection. The `copied_english_opening`
  finding blocks approval when it repeats descriptive English; retain a product-
  only comparison heading only after confirming it contains no untranslated
  reader-facing wording.
  The checker flags missing locale files, empty bodies, repeated English source
  paragraphs, sentences, descriptive lines in reader-facing fences, or copied English word spans, English stopword
  dominance, missing expected scripts, and exact English reader metadata. Treat
  `copied_english_body` as a blocking exact-body fallback finding, even when
  translated front matter differs. Repair English-dominant short paragraphs;
  translated text elsewhere in the file does not make those paragraphs complete.
  The strict gate also blocks one high-confidence English-dominant reader prose
  paragraph, a single exact English paragraph, or a long reader-facing list item
  copied from the source. The paragraph blocker excludes title-cased references,
  linked bibliography entries, code, headings, tables, and paragraphs with
  substantial expected-language script. Review broad mixed-script flags in
  context instead of treating product names or source titles as English prose.
  Keep localized bibliography headings in `REFERENCE_HEADINGS` so translated
  citations do not look like reader prose. The strict paragraph screen skips
  Markdown table rows because copied descriptive cells have their own check,
  and counts accented Latin words as whole tokens before comparing English and
  locale stopwords. In Italian paragraph scoring, keep the apostrophe inside
  elisions such as `all’anno` so the preposition does not count as the
  English word `all`.
  Run it on the temporary
  candidate before integration and again on the frozen in-tree bundle. Do not
  count code fences, tables, headings, shortcodes, linked list entries that
  contain only names, or title-cased list entries as prose for this blocker;
  review those through their dedicated findings.
  Treat each result as a manual-review queue. Inspect
  all reader-facing metadata and prose, resolve confirmed English copy, and
  record any false positives before peer review. Do not approve a bundle solely because the
  checker returns no flags.
  Before repairing a saved leakage report, regenerate it from the current
  source and translation files and inspect the exact flagged text. Reports can
  be stale, and technical names, UI labels, bibliography titles, and mixed
  script prose can trigger screening flags without being English fallbacks.
  Never replace a locale file based on a report summary alone; record the live
  path, exact phrase, and disposition for every confirmed fallback or exception.
  In translated lists of linked products or organizations, translate connective
  prose as well as surrounding sentences. In particular, do not leave the
  English conjunctions `and` or `or` before the final Markdown link. The strict
  fallback checker flags this pattern and CI blocks it. Keep official linked
  names and destinations unchanged.
  Reader-verb flags can match valid words in another language, such as Spanish
  `uses` or French `supports`. Check the complete sentence against its English
  source before changing text; keep grammatical target-language wording and
  disposition a confirmed false positive in the batch report.
  Translate descriptive labels for first-party article links when a localized
  sibling page exists. Keep the URL unchanged. The strict checker blocks an
  unchanged English label when the linked article has a translated title.
  When reviewing a link-label finding, confirm the exact label and its paired
  destination in the report. An unrelated first-party link elsewhere on the
  same page does not make an external product label an internal article link.
  Preserve the exact `StartMail` brand label on links to
  `/articles/secure-email-service-startmail/`. Translate descriptive labels
  such as `StartMail review`.
  Acronym glossary entries also need a localized expansion beside the fixed
  acronym key. Keep the canonical English phrase only when it helps readers
  identify the acronym, and pair it with localized wording. The strict checker
  blocks an expansion copied unchanged from English, including expansions that
  contain no English stopwords, and flags substantial copied phrases inside a
  partially localized expansion. Check repeated acronym keys entry by entry;
  one localized expansion does not clear another occurrence of the same key.
  Repeating the fixed acronym key beside the English expansion does not count
  as localized wording; the checker excludes key tokens from its localization
  threshold.
  When the canonical English phrase remains beside a CJK translation, require at
  least six target-script letters before treating the expansion as localized.
  For German and Dutch, one localized compound must contain at least eight
  letters. Other Latin-script languages need at least two localized words.
  Accents alone do not clear copied English.
  Keep fixed technical keys such as `CI/CD`, `DDoS`, and `QR Code` intact. The
  checker includes mixed-case and slash-separated acronym keys, plus `QR Code`
  and `Qubit`, in its glossary screen. It screens unchanged parenthetical
  acronym expansions in ordinary prose, lists, and blockquotes, including
  acronym keys joined to locale-specific compounds such as German
  `NFC-Zahlung`. It queues bilingual expansions and non-Latin transliterations
  of acronym keys for peer review. Glossary definition lists use their
  dedicated acronym-key check. A fixed acronym in a product or tool list is
  not an expansion.
  Keep the acronym key itself unchanged. Treat `missing_acronym_key` as a
  blocking finding and restore the source key while localizing its expansion.
  Review unchanged one-word technical terms in context. Keep them only when the
  same form is accepted in the target language, such as `JavaScript`; otherwise
  localize them too.
  `Python-Interpreter`/`python-interpreter` is an accepted technical term in
  German and Dutch taxonomy. The checker exempts only that exact term in those
  locales. `cloud computing` is an accepted technical loanword in German,
  Italian, and Romanian taxonomy. The checker exempts only that exact term in
  those locales.
  Table-cell copy findings compare cells within the same table even when a
  translation changes row or column order. Inspect each flagged cell against
  its localized row and do not dismiss it because its coordinates changed.
  The checker exempts a short exact list of reviewed product, standards, and
  fixed-value labels in `TABLE_FIXED_NAMES`. The OpenRouter `A` and `B` endpoint
  IDs use a separate table-context check. Do not add a broad phrase or term
  exemption. Add an exact value only after comparing its source and target row,
  confirming it is a proper product/standard/literal, and adding a regression
  fixture. Translate generic headers such as `Total certifications`.
  Keep exact product names such as `GitHub Enterprise Server` and
  `Plex Media Server` in comparison tables. Localize descriptions such as
  `GitHub Enterprise Server Settings` and `Plex Media Server Settings`.
  Catalan uses `Component` as a standalone table heading. Keep the exception
  restricted to the exact Catalan cell. Translate longer English labels such as
  `Component description`.
  A standalone `Cost` cell is valid in Catalan and Romanian; the checker exempts
  only that exact word, not longer English labels such as `Cost per user`.
  `Performance` is an established French label; keep the checker exemption exact
  to that standalone French word.
  French uses `guide` in localized internal link labels. Accept the shared word
  within otherwise localized labels. The checker still flags a copied complete
  label or shared English wording that independently triggers the detector.
  Translate common English prose verbs when they appear inside localized
  paragraphs. The checker blocks source-matching verbs such as `offers`,
  `provides`, `includes`, and `supports`, even when the rest of the paragraph
  uses the target language. Spanish `uses` is also a valid form of `usar` in
  phrases such as `no lo uses`; the checker exempts only that exact word for
  Spanish. Still inspect the full sentence for English carryover.
  The `Translation English Fallback Check` workflow runs
  `--fail-on-english-fallback` on article bundles changed by the current push or
  pull request. This strict bundle gate blocks missing configured locales and
  source-structure differences in the changed bundle. The workflow also runs
  `--fail-on-english-body-fallback --all` to catch copied or English-dominant
  bodies across the published corpus without failing on unrelated legacy
  findings. The changed-bundle check does not establish whole-corpus coverage;
  use the recursive configured-locale inventory for that audit. For one local
  candidate, pass its exact bundle directory to
  `python3 tools/check_translation_english_leakage.py --fail-on-english-fallback`.
  A locale suffix does not prove that a file contains a translation. Before
  approving a locale file, compare its reader-facing body with `index.en.md`.
  The strict gate must block an unchanged English body even when the filename
  and front matter use the target locale; keep this case covered by a regression
  test.
  It blocks exact English-body copies, copied English prose verbs, copied English expansions in glossary
  entries or lowercase parenthetical prose without a localized explanation,
  copied labels for localized first-party article links, copied English
  calculation labels in reader-facing formulas, one
  high-confidence English-dominant
  reader paragraph, multiple copied English paragraphs, English-dominant prose,
  missing expected scripts, copied reader-facing
  openings, linked-list connectors, English-heavy code comments or sample
  values, copied reader-facing descriptions, image alt text, captions, and
  high-confidence English titles that differ from the source. The metadata
  parser covers quoted, plain, folded, and literal YAML scalars. Exact copied
  titles remain a review finding because product and proper names can be valid.
  The
  CSV also queues retained `vs` comparators for manual review; the abbreviation
  alone does not fail the strict gate. Preserve product names and localize the
  connector when the target-language title needs it. An English list of brands
  is not a localized title. The broader checker
  remains a manual-review gate for shorter copied passages, reader-facing
  examples, headings, exact copied titles, taxonomy values outside the reviewed
  generic-label set, and false positives. Review those
  full-checker findings before approval. Translate
  descriptive values. Keep exact source wording only for a verified official
  name or fixed value, and record the reason.
  Script-aware paragraph ratios miss short English phrases inside otherwise
  localized Bengali, Hindi, Arabic, Japanese, Punjabi, Russian, and Chinese
  prose. Review the CSV's exact two-to-six-word source phrase matches in those
  locales, even when the strict paragraph screen passes. Translate reader-facing
  phrases; preserve only verified names and fixed settings, and record the
  reason. The strict gate blocks reviewed generic descriptors such as
  `Multi-Gigabit` and `Hardware Controller` when copied verbatim. Add a narrow
  regression fixture before adding any new descriptor to the checker. It also
  blocks unchanged generic link anchors such as `Link`; translate bibliography
  labels while keeping their destinations unchanged. Accept standard localized
  compounds such as German `Python-Website` when the language uses the same
  technical loanword.
  For cloud-provider bibliography links, keep provider names such as Amazon Web
  Services (AWS), Microsoft Azure, and Google Cloud Platform, but translate
  descriptive suffixes such as `Security` and `Security and Compliance`. The
  strict checker blocks those three exact copied English labels.
  For Chocolatey links, preserve the brand and destination but translate
  author-written labels such as `Chocolatey documentation on Puppet
  integration`, `Chocolatey module documentation for Ansible`, `Chocolatey
  documentation on package creation`, `Chocolatey Official Website`, and
  `Chocolatey Documentation`. Localize generic labels such as `NuGet Package
  Manager` while preserving the product name. The strict checker blocks each
  exact English label.
  In CSV reports, review `copied_reader_fenced_lines`,
  `copied_unlabeled_fence_lines`, and `copied_reader_code_prose` separately from
  `exact_english_sentences`; fixed
  examples and executable-code comments are distinct findings and must not be
  mistaken for copied article sentences. Before approval, resolve every
  `copied_reader_code_prose` finding in context: translate reader-facing code
  comments, help text, and natural-language sample strings; retain fixed runtime
  output, identifiers, and literal data only with a recorded reason. A clean
  article-prose scan does not approve a locale while copied reader-facing code
  prose remains. In YAML examples, inspect top-level, mapping-level, and
  list-item `name:` labels, plus `msg:` values. These fields can be reader-facing
  even though they are structured values rather than comments. Preserve technical
  package names and identifiers when the field carries literal data.
  In YAML and unlabeled YAML-like examples, translate natural-language values in
  `description:` fields when the example allows localization. Preserve the key
  and interface identifiers. For example, localize `description: Uplink to Core`
  while keeping the interface name intact.
  In an evaluation-record sample, translate natural-language strings at the
  top-level `job` and `input` fields and in the `variants`, `acceptance`, and
  `record` string lists. Keep the keys and schema. Preserve placeholders, paths,
  identifiers, status values, and other machine data. The strict gate reports
  copied text at these slots as `copied_english_yaml_evaluation_record`.
  The checker also flags unchanged prose in executable-fence comments or
  natural-language command strings, and Markdown emphasis that splits a word.
  Preserve command syntax and classify fixed output separately.
  The checker also queues differences in ordered heading levels, Markdown table
  row/cell shapes, ordered and unordered list counts per section, link targets
  and order, shortcode sequences, and fenced-code language inventories. Compare
  each flagged structure with the source and restore omitted content before
  review. These shape signals require human inspection and do not establish
  translation completeness on their own.
  The strict `--fail-on-english-fallback` gate now blocks every
  `markdown_*_mismatch` as well as taxonomy-count mismatches. Do not waive a
  structural blocker from a clean prose scan; inspect the source-aligned item
  or section, restore it, and rerun the strict gate.
  Translate heading fragments for same-page links and canonical root-relative
  `/articles/<slug>/` links when the destination heading is localized. Preserve
  the link path and query. Verify the target heading at the same ordinal in the
  English and destination-locale pages, then confirm the actual ID in pinned
  Hugo output for each changed locale. The strict checker accepts a changed
  cross-article fragment only when the canonical destination has published
  English and requested-locale leaf files with an aligned generated heading.
  Keep the destination articles in the checkout used for the strict check.
  The checker still blocks changed paths and queries, unresolved destinations,
  changed external or noncanonical links, and changed explicit heading IDs.
  Repeated generated heading IDs use Hugo's numeric suffix. Hugo's
  `markup.goldmark.parser.autoHeadingIDType = 'github'` preserves non-ASCII
  letters, drops combining marks, converts spaces to hyphens, and suffixes
  duplicate IDs. Verify anchor behavior with the repository's Hugo version.
- Scan the full translated prose for style violations. A filter requiring Latin
  letters skips paragraphs written entirely in another script.
- Check Punjabi, Bengali, and Hindi for stray letters from other Indic scripts.
  Scan every changed file after the final edits, not only reviewer-cited words.
  A file containing the expected script can still contain stray characters or
  words from another Indic script. Exclude shared punctuation such as danda
  from wrong-script findings.
- Render a copied subset with the real Hugo templates for large multilingual
  batches. Verify expected output files exist, then inspect language metadata,
  article text, image paths, and structured data. Inspect user-facing text emitted
  by localized shortcodes and partials, including image alt/title text and CTA
  labels. A matching source shortcode does not prove its generated output is
  localized. Record English output from a shared component as a separate
  component follow-up instead of silently treating the article as fully localized.
  When scripting a locale matrix, pass locales as an explicit shell array. Do
  not expand a multi-locale scalar as one command argument, which can build an
  invalid combined locale name and destination. Record one exit status and
  expected article path per locale.
  Use `hugo list all --config <build-config-list>` to map each locale source
  path to its rendered permalink. A front matter `slug` or `url` can make the
  output path differ from the article bundle directory.
  Hugo 0.169 does not accept `--resourceDir`. When a copied render needs an
  isolated resource directory, set `resourceDir` in a task-scoped TOML overlay
  and include that overlay after the locale config in `--config`.
  Before starting a locale matrix, run `hugo config --config
  config/_default/config.toml,config/language/<locale>/config.toml,<overlay>`
  with the exact config list used by the build. Check that the effective
  `baseURL`, `timeout`, and `resourceDir` match the intended locale and temporary
  paths. A rendered file left by an earlier attempt does not prove the current
  build used the overlay or completed successfully. Record a fresh exit status
  and log for every locale.
  When checking generated HTML, capture the `lang` value only up to the next
  whitespace or `>` character. For example, `<html lang="fr" itemscope>` has
  language `fr`; a matcher that consumes later attributes reports a false
  mismatch. Verify the expected article path and exact language value.
- Mixed-language sentences need a phrase-level check even when the paragraph is
  mostly translated. The strict checker blocks unchanged generic phrases such
  as `incident response`, `best practices`, and `supply chain`; translate them
  unless a specific product, publication, or organization name requires the
  English wording. It also blocks reviewed phonetic spellings of `incident
  response` in Bengali, Hindi, Punjabi, and Japanese, plus `supply chain` in
  Japanese. Keep any named-entity exception in the review record.
- Treat the locale extension as routing metadata, not evidence of translation.
  Run the blocking leakage check on every candidate before adding it to
  `content/articles/`, then inspect any English-dominant heading, sentence,
  table cell, metadata value, or link label manually. Keep official publication
  titles and product or organization names in their source language when
  needed, but translate descriptive reference labels such as `Best Practice
  Framework`. Record the reason when an English title or name remains.
- Compare every target locale's reader-facing prose, table cells, and repeated
  section rows against the English source and its target language. The
  English-fallback gate does not detect text copied from another locale, so
  inspect parallel German, French, Italian, and other language files for
  cross-language carryover before freezing the candidate.
- Treat a source-matched Windows path that fills an entire table cell as a
  literal identifier, such as `AppData\\Local\\` or
  `C:\\Users\\username\\AppData\\Local\\Temp\\`. Exempt only the path-only
  cell. Keep a cell eligible for English-fallback review when reader-facing
  wording appears beside the path. Accept identical words only when the exact
  full cell is valid target-language vocabulary, such as French `Action`, and
  keep longer English phrases such as `Action required` eligible for review.
- The repository-wide CI regression gate uses
  `--fail-on-english-body-fallback` to block copied English bodies or prose
  paragraphs and English-dominant bodies without failing on unrelated legacy
  structure findings. Before review or commit, run the broader
  `--fail-on-english-fallback` gate on the exact candidate bundle and resolve
  every blocker there.
- When an exact English browser or application UI label must remain so readers
  find the control, add a concise target-language gloss beside it in every
  instruction where the label appears. Translate the surrounding sentence and
  record the literal label and gloss as the reason for retaining English.
  After adding a gloss, compare the complete localized instruction with the
  source. Keep its action verb, surrounding text, and matching punctuation.
  Reject duplicated opening quotes or parentheses left open by a clipped
  replacement, even when the strict checker passes.
  For release-specific walkthroughs, verify exact UI strings against the
  official localization resources for the named release. General support pages
  can retain older wording. Update the English source and every locale when the
  release-specific string differs, then freeze and review the new source hash.
- Distinguish automated structural checks from native-speaker review. Translation
  work does not establish a new technical fact-check of the English source.
- Record strict blocker counts from the checker's terminal summary. The CSV can
  retain locale-level manual-review rows even when strict mode reports zero
  blockers; do not count CSV rows as blockers. Track screening findings and
  documented dispositions separately from strict blockers.

- In Italian and Dutch first-party link labels, allow the loanword
  `privacy` in otherwise translated text. Keep the exact-copy check and
  check other shared English descriptors, such as `guide`. For example,
  `Privacy sui social media` and `Privacy op sociale media` are localized
  versions of `Social Media Privacy`.

## Commit and Integrate Reviewed Bundles

- Before copying or staging a completed bundle, derive the non-English locale set
  from `config/_default/config.toml` in the validation script. Compare the exact
  source, candidate, and destination locale-code sets; stop on any missing or
  extra path. Do not hand-type a locale list in a copy or `git add` command. A
  strict leakage scan can report a missing translation without making the
  omission obvious in a long manual file list.
- In a sparse commit checkout, add the approved article directory with
  `git sparse-checkout add -- <bundle>` before copying candidate files. Check
  that the checkout stays clean and that the complete configured locale set
  exists on disk. A successful `git show` reads the commit object even when the
  sparse checkout omits the corresponding worktree path.
- Before committing a locale bundle, stage its exact reviewed paths and run
  `git diff --cached --check`. Fix extra blank lines at end of newly created
  translation files before commit. Any edit after peer approval requires a new
  frozen manifest and approval of that exact snapshot.
- When translating a Markdown hard line break, use a backslash immediately
  before the newline instead of two trailing spaces. Hugo Goldmark renders both
  forms as a hard break, while the backslash form keeps `git diff --check`
  clean. Preserve the source's rendered line break and verify the changed
  candidate before freezing.
- Check whitespace-only blank lines before freezing a translation candidate, not
  after peer review. If `git diff --cached --check` finds whitespace after
  approval, preserve the approved snapshot, make a new versioned candidate, and
  obtain approval for the new hashes before commit.
- After a bundle passes its assigned peer review and coordinator validation,
  create one local commit containing only that article's translation files.
- In a shared worktree, stage an explicit list of files for one bundle, then
  inspect `git diff --cached --name-only` before committing. Confirm every staged
  path belongs to that bundle and no checker, rule, test, or other article path
  is staged. If another writer is using the shared index, ask them to pause Git
  writes before staging. Do not amend a commit while another writer may have
  staged files. If a commit has mixed scope, record its hash and exact path list,
  then restore the prior commit while preserving all working files; create
  separate commits only after validating each frozen scope.
- Treat the staged-path check as time-sensitive: another writer can stage files
  after the check and before `git commit`. Keep stage, scope check, and commit in
  one serialized Git transaction. After any intervening Git activity or index
  lock, recheck `HEAD` and the full staged path list. If other writers cannot
  pause, defer the commit until they finish instead of risking a mixed bundle.
- If a scoped commit uses a separate `GIT_INDEX_FILE`, record the shared staged
  path list first. After commit, update only the committed bundle paths in the
  shared index from the worktree with `git add -- <exact paths>`. Verify those
  paths no longer appear in `git diff --cached --name-only` and confirm all
  unrelated staged paths remain unchanged. Do not reset the whole shared index.
- Merge each approved bundle into the existing local `master` or `main` checkout
  at the timing the user directs. In a parallel campaign, the user may require
  waiting until every active batch finishes before syncing approved commits.
  Preserve unrelated changes and avoid creating additional worktrees when an
  existing main checkout is usable.
- Push only with explicit user authorization, and use the requested remote
  branch. A commit or local merge does not imply permission to publish. Treat
  publishing and deployment as separate actions requiring their own approval.
