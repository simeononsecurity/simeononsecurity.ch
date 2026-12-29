# Link Verification Before Publishing

Broken or mislabeled links hurt trust and SEO. Route checks by task.

| Check | Guidance |
|---|---|
| Claims, internal destinations, downloads, heading fragments | [sos-article-links](../.agents/skills/sos-article-links/SKILL.md) |
| Approved public URL moves or redirects | [sos-release-validation](../.agents/skills/sos-release-validation/SKILL.md) |
| Evidence for material claims | [sos-fact-checker](../.agents/skills/sos-fact-checker/SKILL.md) |
| Procedures or benchmarks | [sos-reproducibility-review](../.agents/skills/sos-reproducibility-review/SKILL.md) |
| Citation, transcript or dataset origins | [sos-source-provenance-review](../.agents/skills/sos-source-provenance-review/SKILL.md) |
| Lighthouse link findings | [rule 27](27-web-quality-and-lighthouse.md) |
| Canonical URLs | [rule 22](22-seo-metadata-and-structured-markup.md) |

## When This Rule Applies

Before committing, verify every new or touched `http://` or `https://` URL in
Markdown, other content, shortcodes and templates. Include the `link` parameter
of `{{< figure >}}` and front matter (`canonical`, `source`, custom params).
Internal `simeononsecurity.com` links require slug verification against the
content file but skip the HTTP-status check.

## Required Verification Steps

### Step 1 — Confirm the URL resolves (no 404 / no redirect to an error page)

Open the exact public URL in a browser or public web reader. Follow redirects
and inspect the final page. Require rendered content. Reject browser errors,
Cloudflare blocks, "Page not
found" messages, generic homepages and unrelated destinations. Domain-level
redirects fail for specific resources.

For a 404 or unavailable page, find a working replacement before linking
(archived copy, official docs or another authoritative source). For sibling-site
bot blocks, follow the subdomain procedure below.

### Step 2 — Verify the page title / H1 matches your expected topic

Read the destination. Its `<title>` or first `<h1>` must name the topic.
Check the meta description or opening paragraph against both the anchor and
surrounding sentence. Correct mismatches by fixing the anchor or finding the
right page. Correct all three examples.

- "NIST SP 800-53" linking to "NIST SP 800-171 Overview."
- "official CompTIA objectives" redirecting to the CompTIA store homepage.
- "CVE-2024-1234" opening a different CVE on NVD.

For cross-platform Google Chrome Help pages, pin the platform in the URL.
Check the selected tab, H1 and platform-specific steps before citing.
`?co=GENIE.Platform%3DDesktop&hl=en` selects computer security settings.
A bare `?hl=en` opened Android instructions during review.

### Step 3 — Prefer authoritative / canonical sources

Rank URLs for the same resource in this order.

1. Official documentation or specification (e.g. `docs.microsoft.com`, `nist.gov`,
   `nvd.nist.gov`, `tools.ietf.org`, vendor official docs).
2. Official project repository (e.g. `github.com/<official-org>/<project>`).
3. Reputable third-party reference with a stable URL and a named author.
4. Archive.org snapshot as a last resort when the original is gone.

Do not link to paywalled articles, login-gated pages, or transient content (e.g.
social media posts) as primary references.

## How to Use the Web Research Tool

Use an approved public reader (Exa fetch or Jina Reader). Switch to a browser
if the reader misses the target section. A cached extract does not establish current HTTP
status. Check the title and body for "404", "not found" or "error". Compare the
`<title>` or leading `<h1>` and opening paragraph or meta description with the topic.

For ambiguous content, find the canonical URL with `cIv3Kr0mcp0search_google`
before visiting. For example, search an approved public index for
`NIST SP 800-53 Rev 5 official PDF site:nist.gov`, open the candidate and check
the title and revision.

## Local AI Benchmark Sources

For local inference articles, compare a supplied demonstration with its results
file and the runtime's current documentation. Label reused-prefix timings as warm
continuations, not cold prompt processing. Keep tested hardware separate from
current minimum requirements. Distinguish generated packaging files from verified
builds, and syntax checks from interactive application tests. Attribute external
measurements and retain failed attempts in the results summary.

## Internal Link Accuracy

Before committing, verify the expected content file for each internal path
(e.g. `/secot-plus/`, `/articles/foo/`). Use Hugo's `os.FileExists` in templates
or inspect `content/` with filesystem tools. Read the front matter `slug` or
directory name. Never guess.

## Verification Record

For an in-article STS Collective coupon link to a named product, use the code
and offer wording from the matching ad partial. Set the Shopify discount URL's
`redirect` query parameter to the percent-encoded storefront product path.
Verify the redirect ends on the intended product page and inspect the rendered
link for `sponsored` among its `rel` tokens. Reaching the listing verifies the
destination. Checkout redemption requires a separate check.

Verify before commit. No Markdown annotation or runtime artifact is necessary.
For replaced failures, record the original URL in the commit message.

## Summary Checklist

Before committing new or changed URLs, confirm each check.

1. [ ] Open and read each external destination.
2. [ ] Verify HTTP 200 without a 404, error page or unrelated redirect. Document sibling-site exceptions below.
3. [ ] Match title or H1 to anchor topic.
4. [ ] Match description or opening content to context.
5. [ ] Replace failed URLs with working authoritative alternatives.
6. [ ] Resolve all internal links to existing content files.

## Sibling-Site Subdomains Return 403 to Every Automated Fetcher

`simeononsecurity.com` and its tool subdomains sit behind Cloudflare bot protection.
`cIv3Kr0mcp0visit_page`, `fetch_web_content`, and the web-search MCP tools all receive
`HTTP 403 Forbidden` for `heliummap.simeononsecurity.com`, `offloadsearch.simeononsecurity.com`,
`openroamingmap.simeononsecurity.com`, `flockfinder.simeononsecurity.com`,
`eyespy.simeononsecurity.com`, and `atsresumeimprover.simeononsecurity.com`. Cloudflare also blocks image and sitemap fetches
(see `13-image-webp-conversion-pipeline.md`). Treat these responses as a tooling
limit, not evidence of broken links. Verify the mapping without guessing.

1. Fetch the upstream GitHub repository for the same resource
   (`https://github.com/simeononsecurity/<project>`). Every sibling-site repo lists its
   subdomain as the repository homepage in the About panel, which confirms the mapping.
2. Fetch the published page source from
   `https://raw.githubusercontent.com/simeononsecurity/<project>/main/<docs|public>/index.html`
   and read the `<title>` and `<meta name="description">`. The CNAME on the branch
   (`location-search-tool` publishes one at the repo root) confirms the custom domain.
3. Record the failure mode in the commit note: "subdomain returned 403 to automated
   fetch, mapping confirmed via upstream repo homepage and raw page source."

State the method. Never claim an unfetched link works.

## YouTube Metadata and Supplied Transcripts

- If a text fetch fails, check video ID, title and publisher through YouTube's
  public `oembed` endpoint. Set `url` to the watch URL and `format=json`.
  Success verifies identity only. Playback and claims need separate evidence.
  Omit `uploadDate` unless another verified source supplies the date.
- On refresh, recheck retained tutorials. If the public watch page explicitly
  reports unavailability **and** oEmbed returns Not Found, remove the embed
  and introduction in every locale. Keep the verified written procedure.
- If production privacy settings suppress a retained YouTube shortcode, replace
  the empty section with a localized link to the verified watch page. Inspect
  rendered output before changing playback settings.
- For supplied transcripts, replace truncated URLs with verified canonical pages.
  When exact model-file revisions or runtime settings are missing, attribute
  memory-fit estimates to the original source. Separate estimates from
  independently verified benchmarks.
- For questions about descriptions and comments, read both on the public video.
  Record available comment and reply counts at review time. Link reader questions
  and owner reports to comment permalinks. Check performance figures against the
  original test before comparing configurations.

## Research Metrics and Experimental Variants

For research-based articles, inspect the methods and appendices before converting
headline gains into recommendations. Record the model, context budget, baseline,
training status, and serving configuration for each numerical comparison.

Distinguish estimated FLOPs from measured latency, API charges, and task accuracy.
Label illustrative calculations as calculations. Do not present a cache-invalidation
cost multiplier as a reliability improvement. Keep separately configured results
separate even when they share the same model and benchmark names.

For approximate cache reuse, check whether retained states still encode the old
context. Do not describe matching task scores as proof of exact recomputation or
complete removal of deleted information.

## Skill and Plugin Comparisons

Verify the canonical skill distribution separately from the product repository.
Check host-specific support, hook enforcement, runtime dependencies, and licensing
against current documentation. Distinguish copied skill files, host discovery,
dependency readiness, and a verified end-to-end task. Do not call a static scan
fully offline when dependency lookups still contact a service, or call a partial
scan clean. Keep personal installation paths and configuration out of articles.

## Documentation Moves and Soft Error Pages

A documentation URL returning text or HTTP success still needs a body check.
n8n's former `/advanced-ai/accessing-n8n-mcp-server` path returns a Markdown
"Page Not Found" response. Find its replacement through the official
`https://docs.n8n.io/sitemap.md` index, then read the destination. The current
connection guide lives at `/connect/connect-to-n8n-mcp-server`. Verify tool
creation, execution, and permission claims against the deployed version rather
than carrying behavior forward from an older video.

## Vendor Support Dates

For Windows Server support cutoffs, cross-check the [Windows Server release
information table](https://learn.microsoft.com/windows/release-health/windows-server-release-info#windows-server-major-versions-by-servicing-option)
against the product lifecycle page. Automated readers sometimes shift a Pacific Time
cutoff into the following UTC calendar day. Use the vendor's date-only release
table for the reader-facing cutoff and carry the same date across all locales.

## Local Inference Cost and Capacity Arithmetic

For a buy-versus-host comparison, compute local variable cost before dividing by
savings. If hosted cost is less than or equal to local variable cost, the stated
scenario has no positive break-even point. Separate GPU-only power from measured
system power, and generation hours from hours with an assistant open.

For memory estimates, distinguish decimal GB from binary GiB. Include cache
quantization metadata, recurrent state, and runtime buffers. Label a chosen
memory reserve as an assumption unless the exact runtime version documents the
default. Recalculate supplied estimates before presenting them as capacity limits.

## Proxmox Disk Option Semantics

Verify each `qm.conf` disk flag against `generated/qm.conf.5-opts.adoc`
in the official `proxmox/pve-docs` repository before describing effects.

| Flag | Effect |
|---|---|
| `snapshot=1` | QEMU temporary snapshot mode discards writes on shutdown. This flag does not mean "include this disk in Proxmox VM snapshots." |
| `detect_zeroes=1` | Detects and tries to optimize zero writes. |
| `discard=on` | Forwards guest TRIM or UNMAP. |

For qcow2, distinguish logical image-file length (`ls -lh`), host filesystem
allocation (`du -h`) and guest virtual size (offline `qemu-img info`).
For LXC thin-volume reclaim, verify `pct fstrim <CTID>` and its
`--ignore-mountpoints 1` scope in the official `generated/pct.1-synopsis.adoc`.
Never substitute a VM `qm` discard operation for the CT command.

## OEM Power Supply Compatibility Claims

For hardware replacement articles, name the exact chassis variant, backplane revision, PSU model, AC input range, and observed test result. A vendor list for a separate breakout board establishes compatibility with that board only. It does not establish compatibility with an OEM backplane, even when both use an X12 name. Keep a successful start separate from a sustained load test. Record an LED sequence as an observation, not a diagnosis of the PSU or backplane. Check the manufacturer's troubleshooting guide and the exact PSU label before recommending a replacement.
