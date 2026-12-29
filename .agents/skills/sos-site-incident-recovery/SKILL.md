---
name: sos-site-incident-recovery
description: "Triage and recover SimeonOnSecurity site incidents. Use for failed rollouts, stale responses, hosting outages, or rollback decisions tied to a known-good public artifact."
---

# Diagnose and verify site recovery

Read [rule 28](../../../.clinerules/28-website-release-verification.md) for evidence and recovery boundaries.

1. Start read-only. Record symptoms, affected hosts and routes, time, recent changes and an unaffected comparison. Capture status, effective headers and a response marker.
2. Compare intended source, build artifact, hosting deploy and public response with [release validation](../sos-release-validation/SKILL.md). Use [PWA validation](../sos-pwa-validation/SKILL.md) for browser state differences and [third-party integrations](../sos-third-party-integrations/SKILL.md) for provider or policy blocks.
3. Identify the host's last known good artifact and available repair or rollback. On Netlify, verify prior deploy availability and account for queued production publishes.
4. Before an authorized change, record expected effect, evidence and scope. Preserve source and generated-branch history unless the user approves a specific operation.
5. After authorized recovery, check deployment marker, status and browser behavior on affected and comparison routes on the public host. Record recovery time and outstanding issues. Use [site CI maintenance](../sos-site-ci-maintenance/SKILL.md) for separate workflow corrections.
