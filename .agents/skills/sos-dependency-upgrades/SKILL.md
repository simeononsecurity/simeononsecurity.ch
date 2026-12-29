---
name: sos-dependency-upgrades
description: "Upgrade SimeonOnSecurity Hugo, Node packages, theme dependencies, and pinned GitHub Actions. Use for version changes, lockfile maintenance, compatibility checks, or dependency advisories."
---

# Upgrade a site dependency

Read [rule 29](../../../.clinerules/29-site-build-maintenance.md) for manifest ownership and build parity.

1. Identify the active consumer and installation or runtime environment. Record the baseline. Inspect root [package manifest](../../../package.json) and [lockfile](../../../package-lock.json), selected theme manifest, [Dependabot configuration](../../../.github/dependabot.yml), and applicable CI pins.
2. Check vendor release notes, runtime support, and relevant advisories for exact versions. Locate affected feature use on the site. For Actions, verify upstream release-to-commit mapping and review permission changes.
3. Update the scoped pin or regenerate the owning lockfile with its package manager. Inspect transitive changes and preserve unrelated updates. Use [site CI maintenance](../sos-site-ci-maintenance/SKILL.md) for workflow or build contract changes.
4. Compare baseline and candidate with intended toolchain versions and site configs. Use [Hugo validation](../sos-hugo-validation/SKILL.md) and [web quality](../sos-web-quality/SKILL.md) for affected renders and browser paths. Report exact versions, warnings, advisory applicability, and completed checks.
