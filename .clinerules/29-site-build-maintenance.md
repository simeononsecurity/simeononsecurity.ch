# Site Build and Dependency Maintenance

**Workflow changes**

Use [sos-site-ci-maintenance](../.agents/skills/sos-site-ci-maintenance/SKILL.md)
for triggers, locale selection, validation jobs and build outputs.

- Trace ownership to the [matrix](../.github/workflows/branch_build_hugo.yml),
  [English](../.github/workflows/branch_build_hugo_en.yml),
  [alternate English](../.github/workflows/branch_build_hugo_en_alt.yml) or
  [Pages workflow](../.github/workflows/branch_build_hugo_en_github.yml).
  Check event filters separately from job conditions. Matrix detect selects
  locales. [HTML validation](../.github/workflows/html_verify_built.yml)
  watches generated branch output. Validate only the intended artifact.
- Preserve build flags, GitInfo history and generated branch or Pages destination
  unless the request changes them. Follow [rule 14](14-xml-feed-and-sitemap-validation.md)
  for locale minification and [rule 28](28-website-release-verification.md) for
  live deployment evidence.
- Test trigger changes in a non-publishing fixture or isolated build before
  relying on hosted runs. Follow rule 28 authorization for pushes, dispatches
  or production changes.

**Netlify artifacts**

Run `bash tools/check_netlify_paths.sh public` after Hugo builds and before source
removal or generated branch pushes. The check rejects literal `#`, `?` and `%`
in file and directory names. For taxonomy failures, fix
[source front matter](04-article-front-matter-and-media.md#front-matter) and rebuild.

**Dependency changes**

Use [sos-dependency-upgrades](../.agents/skills/sos-dependency-upgrades/SKILL.md)
for Hugo, package manifests or lockfiles, theme dependencies and Action pins.

- Check the manifest at the workflow install location. Distinguish the active
  theme, root package manifests and Dependabot paths.
- Update the actual consumer and its lockfile. Verify pinned versions in build
  output under [rule 08](08-clinerules-maintenance.md).
