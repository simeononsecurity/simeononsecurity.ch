# Link Verification Before Publishing

Every external URL placed in content, front matter, or templates must be verified
before the file is committed. A broken link or a mislabeled link hurts reader trust
and SEO. Apply this rule to all new links and to any existing links you touch while
editing a file.

Use [sos-article-links](../.agents/skills/sos-article-links/SKILL.md) when
checking claims, internal destinations, downloads, or heading fragments. Use
[sos-release-validation](../.agents/skills/sos-release-validation/SKILL.md)
when verifying an approved public URL move or redirect.

Use [sos-fact-checker](../.agents/skills/sos-fact-checker/SKILL.md) when
checking whether cited evidence supports material claims. Use
[sos-reproducibility-review](../.agents/skills/sos-reproducibility-review/SKILL.md)
when the assignment requires reviewing a procedure or benchmark result.
Use [sos-source-provenance-review](../.agents/skills/sos-source-provenance-review/SKILL.md)
when tracing citations, transcripts, or datasets to their original source.

Use [rule 27](27-web-quality-and-lighthouse.md) for Lighthouse link findings
and [rule 22](22-seo-metadata-and-structured-markup.md) for canonical URLs.

## When This Rule Applies

- Any `http://` or `https://` URL added to a markdown file, shortcode, or template.
- The `link` parameter of a `{{< figure >}}` shortcode.
- URLs in front matter (e.g. `canonical`, `source`, or custom params).
- Internal `simeononsecurity.com` links are exempt from the HTTP-status check but
  must still be checked for slug accuracy against the actual content file.

## Required Verification Steps

### Step 1 — Confirm the URL resolves (no 404 / no redirect to an error page)

Open the exact public URL with an available browser or public web reader. Inspect the final destination after redirects. A valid page must:

- Return rendered content (not a browser error, Cloudflare block page, or "Page not
  found" message).
- Not redirect to a generic homepage or unrelated page (domain-level redirects count
  as broken for the specific resource).

If the page returns 404 or is otherwise unavailable, find a working replacement
(archived version, official docs, alternative authoritative source) before adding
the link.

### Step 2 — Verify the page title / H1 matches your expected topic

After fetching the page, read the returned content and confirm:

- The `<title>` tag or the first `<h1>` contains the topic you are linking to.
- The page description (meta description or opening paragraph) is topically
  consistent with the anchor text and the surrounding sentence.

**Mismatch examples that must be corrected:**
- Anchor text says "NIST SP 800-53" but the page title is "NIST SP 800-171 Overview."
- Anchor text says "official CompTIA objectives" but the page redirected to the
  CompTIA store homepage.
- Anchor text says "CVE-2024-1234" but the NVD page shows a different CVE.

If the title or description does not match, either update the anchor text to
accurately describe the destination, or find a page that does match.

For Google Chrome Help pages shared across computer and mobile platforms, pin the
intended platform in the URL and inspect the selected tab. For example,
`?co=GENIE.Platform%3DDesktop&hl=en` selects the computer instructions for Chrome's
security settings. A bare `?hl=en` link opened the Android instructions during an
article review. Confirm the H1 and platform-specific steps before citing the page.

### Step 3 — Prefer authoritative / canonical sources

When choosing between multiple URLs for the same resource, use this priority order:

1. Official documentation or specification (e.g. `docs.microsoft.com`, `nist.gov`,
   `nvd.nist.gov`, `tools.ietf.org`, vendor official docs).
2. Official project repository (e.g. `github.com/<official-org>/<project>`).
3. Reputable third-party reference with a stable URL and a named author.
4. Archive.org snapshot as a last resort when the original is gone.

Do not link to paywalled articles, login-gated pages, or transient content (e.g.
social media posts) as primary references.

## How to Use the Web Research Tool

For a public destination, use an approved public-source reader, such as Exa fetch or Jina Reader. Use a browser when the reader cannot show the target section. A cached extract does not establish a current HTTP response.

Read the returned text for:
- HTTP status signals (look for "404", "not found", "error" in the body or title).
- The page `<title>` or leading `<h1>`.
- The opening paragraph or meta description to confirm topic alignment.

If the page content is ambiguous, use `cIv3Kr0mcp0search_google` to find the
canonical URL for the resource before visiting it.

For example, search an approved public index for `NIST SP 800-53 Rev 5 official PDF site:nist.gov`, open the candidate, and verify its title and revision.

## Local AI Benchmark Sources

For local inference articles, compare a supplied demonstration with its results
file and the runtime's current documentation. Label reused-prefix timings as warm
continuations, not cold prompt processing. Keep tested hardware separate from
current minimum requirements. Distinguish generated packaging files from verified
builds, and syntax checks from interactive application tests. Attribute external
measurements and retain failed attempts in the results summary.

## Internal Link Accuracy

For links to other pages on this site (relative paths like `/secot-plus/` or
`/articles/foo/`):

- Confirm the target content file exists at the expected path before committing.
- Use `os.FileExists` (in Hugo templates) or check `content/` with the filesystem
  tools in this environment.
- Do not guess at slugs. Read the actual front matter `slug` or directory name.

## Verification Record

For an in-article STS Collective coupon link to a named product, use the code
and offer wording from the matching ad partial. Set the Shopify discount URL's
`redirect` query parameter to the percent-encoded storefront product path.
Verify the redirect ends on the intended product page and inspect the rendered
link for `sponsored` among its `rel` tokens. Reaching the listing verifies the
destination. Checkout redemption requires a separate check.

You do not need to add a comment or annotation to the markdown file. The verification
is a pre-commit check, not a runtime artifact. If a link fails verification and you
replaced it, note the original URL in your commit message so the change is traceable.

## Summary Checklist

Before committing any file that contains new or changed URLs:

1. [ ] Opened each new or changed external URL and read the destination.
2. [ ] Confirmed HTTP 200 (no 404, no error page, no unrelated redirect).
3. [ ] Confirmed page title / H1 matches the anchor text topic.
4. [ ] Confirmed page description or opening content is topically consistent.
5. [ ] Replaced any failed URLs with a working authoritative alternative.
6. [ ] Confirmed all internal links resolve to an existing content file.

## Sibling-Site Subdomains Return 403 to Every Automated Fetcher

`simeononsecurity.com` and its tool subdomains sit behind Cloudflare bot protection.
`cIv3Kr0mcp0visit_page`, `fetch_web_content`, and the web-search MCP tools all receive
`HTTP 403 Forbidden` for `heliummap.simeononsecurity.com`, `offloadsearch.simeononsecurity.com`,
`openroamingmap.simeononsecurity.com`, `flockfinder.simeononsecurity.com`,
`eyespy.simeononsecurity.com`, and `atsresumeimprover.simeononsecurity.com`. This is a
tooling limitation, not a broken link, and it is the same wall documented in
`13-image-webp-conversion-pipeline.md` for image and sitemap fetches.

**When a subdomain 403s, verify the target a different way instead of guessing:**

1. Fetch the upstream GitHub repository for the same resource
   (`https://github.com/simeononsecurity/<project>`). Every sibling-site repo lists its
   subdomain as the repository homepage in the About panel, which confirms the mapping.
2. Fetch the published page source from
   `https://raw.githubusercontent.com/simeononsecurity/<project>/main/<docs|public>/index.html`
   and read the `<title>` and `<meta name="description">`. The CNAME on the branch
   (`location-search-tool` publishes one at the repo root) confirms the custom domain.
3. Record the failure mode in the commit note: "subdomain returned 403 to automated
   fetch, mapping confirmed via upstream repo homepage and raw page source."

Do not add a "link works" claim for a subdomain you could not fetch. State the
verification method instead.


## YouTube Metadata and Supplied Transcripts

When a YouTube watch page fails in a text fetcher, verify its video ID, title, and
publisher through YouTube's public `oembed` endpoint with the watch URL as the
`url` parameter and `format=json`. A successful metadata response verifies the
video identity, not playback or the accuracy of its claims. Omit `uploadDate`
unless another verified source supplies it.

When refreshing an existing article, recheck any retained tutorial video. If
the public watch page explicitly reports the video unavailable and oEmbed also
returns Not Found, remove the embed and its introduction from each locale.
Keep the verified written procedure in the article.

When the production privacy setting suppresses a retained YouTube shortcode,
replace an empty video section with a localized link to the verified watch page.
Check the rendered output before changing any playback setting.

For articles based on supplied transcripts, replace truncated source URLs with
verified canonical pages. Attribute memory-fit estimates to their original source
when exact model-file revisions or runtime settings are unavailable. Keep those
estimates separate from independently checked benchmark results.

When a user asks about a video's description and comments, read both on the
public video. Record how many comments and replies were available at the time.
Link a reader question or owner report to its comment permalink, then check
performance figures against the original test before comparing configurations.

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

Check each `qm.conf` disk flag in the generated option reference before describing its effect. In particular, `snapshot=1` activates QEMU's temporary snapshot mode and discards writes when the VM shuts down. It does not mean "include this disk in Proxmox VM snapshots." Keep `detect_zeroes=1` separate from `discard=on`: the former detects and tries to optimize zero writes, while the latter forwards guest TRIM or UNMAP. Verify both descriptions against `generated/qm.conf.5-opts.adoc` in the official `proxmox/pve-docs` repository.

For qcow2 size claims, keep `ls -lh` logical image-file length, `du -h` host filesystem allocation, and offline `qemu-img info` guest virtual size separate. For LXC thin-volume reclaim, verify `pct fstrim <CTID>` and its `--ignore-mountpoints 1` scope in the official `generated/pct.1-synopsis.adoc`. Do not substitute a VM `qm` discard operation for the CT command.

## OEM Power Supply Compatibility Claims

For hardware replacement articles, name the exact chassis variant, backplane revision, PSU model, AC input range, and observed test result. A vendor list for a separate breakout board establishes compatibility with that board only. It does not establish compatibility with an OEM backplane, even when both use an X12 name. Keep a successful start separate from a sustained load test. Record an LED sequence as an observation, not a diagnosis of the PSU or backplane. Check the manufacturer's troubleshooting guide and the exact PSU label before recommending a replacement.
