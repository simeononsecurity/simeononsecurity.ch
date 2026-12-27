# Site Build and Dependency Maintenance

Use [sos-site-ci-maintenance](../.agents/skills/sos-site-ci-maintenance/SKILL.md)
when editing workflow triggers, locale selection, validation jobs, or build outputs.
Use [sos-dependency-upgrades](../.agents/skills/sos-dependency-upgrades/SKILL.md)
when changing Hugo, package manifests or lockfiles, theme dependencies, or Action pins.

- Trace changes to the owning [matrix](../.github/workflows/branch_build_hugo.yml),
  [English](../.github/workflows/branch_build_hugo_en.yml),
  [alternate English](../.github/workflows/branch_build_hugo_en_alt.yml), or
  [Pages workflow](../.github/workflows/branch_build_hugo_en_github.yml).
  Check event filters and job conditions separately. The matrix detect job selects
  locales. [HTML validation](../.github/workflows/html_verify_built.yml) watches
  generated branch output. Keep validation scoped to the intended artifact.
- Preserve the applicable build flags, GitInfo history, and generated branch or
  Pages destination unless the request changes that contract. Use
  [rule 14](14-xml-feed-and-sitemap-validation.md) for per-locale minification
  and [rule 28](28-website-release-verification.md) for live deployment evidence.
- Run `bash tools/check_netlify_paths.sh public` after Hugo builds a Netlify
  artifact, before the workflow removes source files or pushes a generated
  branch. The check rejects literal `#`, `?`, and `%` in filenames and
  directory names. For a taxonomy failure, repair the [source front
  matter](04-article-front-matter-and-media.md#front-matter) and rebuild.
- Check the manifest at the workflow's install location. The site's active theme,
  root package manifests, and Dependabot's monitored paths are separate evidence.
  Update the actual consumer and its owning lockfile. Verify the pinned versions
  in the build output under [rule 08](08-clinerules-maintenance.md).
- Check trigger changes in a non-publishing fixture or isolated build before
  relying on a hosted run. Follow rule 28's authorization boundary for a push,
  dispatch, or production mutation.
