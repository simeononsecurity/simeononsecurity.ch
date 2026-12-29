# Website Release and Route Verification

Use the [release validation skill](../.agents/skills/sos-release-validation/SKILL.md) when verifying a deployment or changing public URLs. Use [rule 08](08-clinerules-maintenance.md) for build scope and the CI-pinned Hugo binary. Follow [rule 15](15-hugo-internal-template-overrides-and-relative-urls.md) for triggers and `bump.md`.

## Trace the deployed revision

- Start with the requested source commit, changed paths, and expected routes and locales. Read the applicable [matrix](../.github/workflows/branch_build_hugo.yml), [English](../.github/workflows/branch_build_hugo_en.yml), [alternate English](../.github/workflows/branch_build_hugo_en_alt.yml), or [GitHub Pages](../.github/workflows/branch_build_hugo_en_github.yml) workflow to confirm its triggers and output destination.
- Match the Actions run to the source SHA and check the affected build jobs. For branch builds, identify the generated `website-*` revision associated with the run. The current branch tip alone does not establish which run produced it. For GitHub Pages, check the deployed artifact and deployment result. For Netlify, match the deployment revision to the generated branch revision when deployment evidence is available.
- Request the intended public host and route. Record the UTC time, status, final URL, and a visible or machine-readable marker for the change. Inspect effective headers when diagnosing hosting or caching. Distinguish stale edge or browser responses from a stale generated artifact when the available evidence permits.
- Record local render, CI, generated output, hosting deployment, and public response separately. Mark pending jobs and unavailable evidence explicitly. A green build by itself establishes only the state of the build.

## Preserve public routes

- For a move, record each affected old and new URL before editing. Inspect Hugo aliases, [`static/_redirects`](../static/_redirects), and host-specific rule order. Verify the expected first response and the final destination. A `200` rewrite keeps the original address. An HTTP redirect changes it. For a Hugo alias, inspect the generated alias document and verify its destination in the browser.
- Compare legacy and destination bodies in each locale before redirecting. Preserve useful localized material, existing heading IDs, and direct asset URLs. Check authored inbound links and generated links from related cards, language selectors, and listings. When an old URL returns `404`, use Git history or an archived artifact to establish the historical route and check its heading IDs separately from the live response.
- Verify the final page's content and canonical. Check affected locale alternates and sitemap entries under [rules 22](22-seo-metadata-and-structured-markup.md) and [14](14-xml-feed-and-sitemap-validation.md). When a listing changes, follow its next-page link and open the same paginated route directly.
- Keep verification read-only unless the user authorizes the release action. A missing workflow run, stale response, or failed check does not authorize a push, dispatch, deployment, or cache purge.

## Diagnose release incidents

- For a Netlify invalid filename error, inspect the generated artifact on disk.
  Run `bash tools/check_netlify_paths.sh <publish-directory>` to find unsafe
  file and directory names. For a taxonomy path, locate the source `tags` or
  `genre` value under [rule 04](04-article-front-matter-and-media.md#front-matter).
  Rebuild with the CI locale config and verify the replacement term and its links.
- Use [sos-site-incident-recovery](../.agents/skills/sos-site-incident-recovery/SKILL.md)
  when a public route is broken, stale, or recovering from a failed rollout.
  Identify the failing layer and a known-good artifact before proposing a change.
- A prior Netlify deploy is a recovery candidate only after confirming its
  availability and revision. Check pending production publishes when planning a
  rollback. Verify public markers and affected routes after an authorized action.

## Verify public downloads

- Use [sos-public-file-delivery](../.agents/skills/sos-public-file-delivery/SKILL.md)
  when adding, replacing, moving, or verifying a downloadable file.
- Check the existing URL and effective cache policy before replacing a file.
  Follow the filename versioning convention for long-cached downloads in
  [`netlify.toml`](../netlify.toml). For a scope-limited edit that preserves
  the name and format, keep the requested URL and account for the existing cache.
- Verify the rendered download destination, the emitted file, and the public
  response at their respective stages. Compare the served bytes with the verified
  built file when live delivery is in scope.
