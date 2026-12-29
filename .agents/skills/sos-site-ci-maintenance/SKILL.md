---
name: sos-site-ci-maintenance
description: "Maintain SimeonOnSecurity GitHub Actions for Hugo builds, locale selection, and repository validation. Use for workflow triggers, matrix changes, generated artifacts, and CI regressions."
---

# Maintain site CI

Read [rule 29](../../../.clinerules/29-site-build-maintenance.md) for workflow ownership and [rule 28](../../../.clinerules/28-website-release-verification.md) for release verification.

1. Map event, branch and paths to the [matrix workflow](../../../.github/workflows/branch_build_hugo.yml), affected English workflow and any separate validation workflow. Trace locale detection, build config, destination and downstream triggers. Record whether each workflow writes a generated branch, deploys Pages or only checks inputs.
2. Edit the owning job, filter or shared input within scope. Preserve configured locales, Git history for GitInfo, per-locale flags, permissions and artifact paths unless the request changes them.
   - For toolchain or Action pin changes, use [dependency upgrades](../sos-dependency-upgrades/SKILL.md).
   - In every workflow pushing a Netlify branch, keep `bash tools/check_netlify_paths.sh public` after Hugo rendering and before source cleanup. When changing this check, test a clean build and a fixture with unsafe path components.
3. Verify locally with a non-publishing fixture or isolated build. Check YAML, expressions and representative builds with [Hugo validation](../sos-hugo-validation/SKILL.md). Test job selection for locale-only, shared and unrelated changes. For marked detect block edits, also test manual locale selection and fallback without the prior commit.
4. Report expected and observed job selection and generated outputs. For an authorized run, match the source SHA and trace any public deployment with [release validation](../sos-release-validation/SKILL.md).

For workflow security audits, use `harden-github-actions` from the [external skill catalog](../../../docs/external-agent-skills.md#build-and-content-verification). For requested Python validator test-strength audits, use `mutation-testing-python` in an isolated checkout.
