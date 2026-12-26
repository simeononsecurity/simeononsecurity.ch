---
name: sos-form-delivery
description: "Verify SimeonOnSecurity contact and signup form delivery. Use for provider registration, rendered fields, keyboard operation, validation states, and approved end-to-end delivery tests."
---

# Verify form delivery

Read [rule 31](../../../.clinerules/31-public-contact-and-contributions.md) for provider checks and test scope.

1. Trace the relevant [contact form](../../../content/contactus/index.html) or [signup partial](../../../layouts/partials/mailerlite.html) to the built HTML, submit handler, destination, and expected success path. Record form and field names, validation, spam controls, and fallback behavior.
2. For Netlify, inspect static detection markup and the hosted registration when available. Compare the hosted hidden `form-name` with the intended form. For signup, verify the applicable provider, origin, and script behavior with [third-party integrations](../sos-third-party-integrations/SKILL.md).
3. Use an isolated fixture or authorized preview with synthetic data. Use [accessibility](../sos-accessibility/SKILL.md) to check keyboard operation, names, errors, focus, and status feedback. Exercise validation, success, and failure as the fixture supports. Keep existing spam controls active.
4. With authorization for provider-side submission, verify the actual delivery result and distinguish it from a local success state. Record the route, deploy or fixture, observed states, and unverified delivery stages.
