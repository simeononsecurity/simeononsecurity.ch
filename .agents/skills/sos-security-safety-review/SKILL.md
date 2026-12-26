---
name: sos-security-safety-review
description: "Review SimeonOnSecurity technical guidance for unsafe defaults, excessive permissions, risky operations, unsupported security claims, and missing safeguards. Use for the security and safety reviewer role."
---

# Review security and safety guidance

Read [rule 32](../../../.clinerules/32-website-review.md). Keep this assignment focused on defensive explanation, safe defaults, and consequences of following the guidance.

1. Identify the supported environment, required permissions, trust boundary, and expected effects. Check examples for unnecessary privilege, insecure assumptions, loss of data or access, and omitted verification or recovery steps.
2. Use [fact checker](../sos-fact-checker/SKILL.md) for security claims, [OPSEC review](../sos-opsec-review/SKILL.md) for exposure, and [reproducibility review](../sos-reproducibility-review/SKILL.md) only for permitted, non-destructive checks. Keep exploit execution, attack replication, and protection bypass outside the assignment.
3. Report the location, affected reader, likely consequence, supporting reference, and safer correction. Record any environment assumptions you could not verify.
