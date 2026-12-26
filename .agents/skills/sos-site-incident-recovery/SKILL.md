---
name: sos-site-incident-recovery
description: "Triage and recover SimeonOnSecurity site incidents. Use for failed rollouts, stale responses, hosting outages, or rollback decisions tied to a known-good public artifact."
---

# Diagnose and verify site recovery

Read [rule 28](../../../.clinerules/28-website-release-verification.md) for evidence and recovery boundaries.

1. Record the symptom, affected hosts and routes, time, recent changes, and an unaffected comparison. Capture status, effective headers, and a response marker. Start with read-only checks.
2. Use [release validation](../sos-release-validation/SKILL.md) to compare the intended source, build artifact, hosting deploy, and public response. Use [PWA validation](../sos-pwa-validation/SKILL.md) if browser state differs, and [third-party integrations](../sos-third-party-integrations/SKILL.md) if a provider or policy blocks the route.
3. Identify the last known good artifact and the available repair or rollback action for the affected host. On Netlify, verify the prior deploy is still available and account for any queued production publish. Record the expected effect, evidence, and scope before an authorized change. Keep source and generated-branch history intact unless the user approves a specific operation.
4. After an authorized recovery, verify affected and comparison routes on the public host. Check the expected deployment marker, status, and browser behavior. Record recovery time and outstanding issues. Use [site CI maintenance](../sos-site-ci-maintenance/SKILL.md) for a separate workflow correction.
