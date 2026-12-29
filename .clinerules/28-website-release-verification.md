# Website Release and Route Verification

Use [release validation](../.agents/skills/sos-release-validation/SKILL.md) for
deployments or public URL changes, [rule 08](08-clinerules-maintenance.md) for
build scope and CI-pinned Hugo, and
[rule 15](15-hugo-internal-template-overrides-and-relative-urls.md) for triggers
and `bump.md`.

Keep verification read-only. Missing runs, stale responses and failed checks
never authorize a push, dispatch, deployment or cache purge. Require user
authorization for each release action.

## Trace the deployed revision

Record each stage separately. Mark pending jobs and unavailable evidence.
A green build proves only build success.

| Stage | Evidence |
|---|---|
| Source and local render | Start with requested commit, changed paths, expected routes and locales. Record local render results. |
| CI | Confirm triggers and destination in the applicable [matrix](../.github/workflows/branch_build_hugo.yml), [English](../.github/workflows/branch_build_hugo_en.yml), [alternate English](../.github/workflows/branch_build_hugo_en_alt.yml) or [GitHub Pages](../.github/workflows/branch_build_hugo_en_github.yml) workflow. Match Actions run to source SHA and inspect affected jobs. |
| Generated output | Identify the run's `website-*` revision for branch builds. Branch tip alone cannot identify the originating run. For Pages, inspect the deployed artifact. |
| Hosting | Check Pages deployment result. When evidence permits, match Netlify deployment revision to generated branch revision. |
| Public response | Request intended host and route. Record UTC time, status, final URL and visible or machine-readable change marker. For hosting/cache issues inspect effective headers. Where possible distinguish stale edge or browser responses from stale artifacts. |

## Preserve public routes

- **Before moving**, record each old and new URL. Inspect Hugo aliases,
  [`static/_redirects`](../static/_redirects) and host-specific rule order.
  For old URLs returning `404`, establish historical routes and heading IDs
  separately from live responses via Git history or archived artifacts.
- **Before redirecting**, compare old and destination bodies per locale.
  Preserve useful localized content, heading IDs and direct asset URLs. Check
  authored inbound links and generated links from related cards, language selectors and listings.
- **Test routing.** Verify expected first response and final destination.
  A `200` rewrite retains the address. HTTP redirects change the address.
  Inspect generated Hugo alias documents and verify destinations in a browser.
- **Test destinations.** Verify content, canonical, affected locale alternates
  and sitemap entries under [rules 22](22-seo-metadata-and-structured-markup.md)
  and [14](14-xml-feed-and-sitemap-validation.md). For changed listings, follow
  the next-page link and open the same paginated route directly.

## Diagnose release incidents

- **Invalid Netlify filename.** Inspect the on-disk artifact with
  `bash tools/check_netlify_paths.sh <publish-directory>` for unsafe file and
  directory names. Trace taxonomy paths to source `tags` or `genre` under
  [rule 04](04-article-front-matter-and-media.md#front-matter). Rebuild with
  CI locale config. Verify the replacement term and links.
- **Public route incidents.** For broken or stale routes or recovery from a failed rollout, use
  [sos-site-incident-recovery](../.agents/skills/sos-site-incident-recovery/SKILL.md).
  Identify the failing layer and known-good artifact before proposing changes.
- **Rollback.** Confirm a prior Netlify deploy's availability and revision
  before considering recovery. Check pending production publishes. Verify
  public markers and affected routes after authorized action.

## Verify public downloads

Use [sos-public-file-delivery](../.agents/skills/sos-public-file-delivery/SKILL.md)
to add, replace, move or verify downloads.

- Before replacement, inspect existing URL and effective cache policy. Follow
  [`netlify.toml`](../netlify.toml) filename versioning for long-cached downloads.
  For edits restricted to the same name and format, preserve the requested
  URL and account for existing caches.
- Verify rendered destination, emitted file and public response at their
  respective stages. For live delivery, compare served bytes with the verified build file.
