---
name: sos-site-ci-maintenance
description: "Maintain SimeonOnSecurity GitHub Actions for Hugo builds, locale selection, and repository validation. Use for workflow triggers, matrix changes, generated artifacts, and CI regressions."
---

# Maintain site CI

Use the [external skill catalog](../../../docs/external-agent-skills.md#build-and-content-verification) for `harden-github-actions` when auditing workflow security. For a requested test-strength audit of a Python validator, use `mutation-testing-python` in an isolated checkout.

Keep `bash tools/check_netlify_paths.sh public` between Hugo rendering and source cleanup in each workflow that pushes a Netlify branch. Exercise the check on a clean build and on a fixture with unsafe path components when changing the check.

Read [rule 29](../../../.clinerules/29-site-build-maintenance.md) for workflow ownership and [rule 28](../../../.clinerules/28-website-release-verification.md) for release verification.

1. Map the event, branch, and paths to the [matrix workflow](../../../.github/workflows/branch_build_hugo.yml), the affected English workflow, and any separate validation workflow. Trace locale detection, build configuration, output destination, and downstream job triggers. Record whether the workflow writes a generated branch, deploys Pages, or only checks inputs.
2. Change the owning job, filter, or shared input within scope. Preserve configured locales, Git history for GitInfo, per-locale flags, permissions, and artifact paths unless the request changes them. Use [dependency upgrades](../sos-dependency-upgrades/SKILL.md) when changing a toolchain or Action pin.
3. Check expected decisions for a locale-only change, a shared change, and an unrelated change. When editing the marked detect block, also exercise manual locale selection and fallback when the prior commit is unavailable. Check YAML, expressions, and representative builds with [Hugo validation](../sos-hugo-validation/SKILL.md). Use a non-publishing fixture or isolated build for local verification.
4. Report expected and observed job selection and generated outputs. When checking an authorized run, match its source SHA and use [release validation](../sos-release-validation/SKILL.md) to trace any public deployment.
