---
name: sos-form-delivery
description: "Verify SimeonOnSecurity contact and signup form delivery. Use for provider registration, rendered fields, keyboard operation, validation states, and approved end-to-end delivery tests."
---

# Verify form delivery

Read [rule 31](../../../.clinerules/31-public-contact-and-contributions.md) for provider checks and test scope.

1. Trace the [contact form](../../../content/contactus/index.html) or [signup partial](../../../layouts/partials/mailerlite.html) through built HTML, submit handler, destination and expected success path. Record form and field names, validation, spam controls and fallback behavior.
2. For Netlify, inspect static detection markup and hosted registration when available. Compare the hosted hidden `form-name` with the intended form. For signup, verify provider, origin and script behavior with [third-party integrations](../sos-third-party-integrations/SKILL.md).
3. Test synthetic data in an isolated fixture or authorized preview. Keep existing spam controls active. Exercise validation, success and failure where supported. Check keyboard operation, names, errors, focus and status feedback with [accessibility](../sos-accessibility/SKILL.md).
4. Only submit to the provider with authorization. Then verify actual delivery separately from local success. Record route, deploy or fixture, observed states and unverified delivery stages.
