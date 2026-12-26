---
name: sos-dependency-upgrades
description: "Upgrade SimeonOnSecurity Hugo, Node packages, theme dependencies, and pinned GitHub Actions. Use for version changes, lockfile maintenance, compatibility checks, or dependency advisories."
---

# Upgrade a site dependency

Read [rule 29](../../../.clinerules/29-site-build-maintenance.md) for manifest ownership and build parity.

1. Locate the active consumer and record the baseline. Inspect the root [package manifest](../../../package.json) and [lockfile](../../../package-lock.json), the selected theme's manifest, [Dependabot configuration](../../../.github/dependabot.yml), and the applicable CI pins. Confirm which environment installs or runs the dependency.
2. Check vendor release notes, supported runtime versions, and relevant advisories for the exact versions. Identify which part of the site uses the affected feature. For Actions, verify the upstream release-to-commit mapping and review permission changes.
3. Update the scoped pin or regenerate the owning lockfile using its package manager. Inspect transitive changes and preserve unrelated updates. Use [site CI maintenance](../sos-site-ci-maintenance/SKILL.md) when the workflow or build contract changes.
4. Compare a baseline and candidate using the intended toolchain versions and site configs. Use [Hugo validation](../sos-hugo-validation/SKILL.md) and [web quality](../sos-web-quality/SKILL.md) for affected renders and browser paths. Report exact versions, warnings, advisory applicability, and checks performed.
