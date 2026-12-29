---
name: sos-disclosure-maintenance
description: "Maintain the public SimeonOnSecurity security.txt and vulnerability-reporting guidance. Use for expiry, canonical routes, approved reporting contacts, and consistency across served copies."
---

# Maintain responsible-disclosure information

Read [rule 31](../../../.clinerules/31-public-contact-and-contributions.md) for public disclosure maintenance and report handling.

1. Compare [SECURITY.md](../../../SECURITY.md), the [root file](../../../static/security.txt), the [well-known source](../../../static/.well-known/security.txt), and the [rewrite target](../../../static/well-known/security.txt). Trace routing in [the redirects file](../../../static/_redirects). List expected public routes and approved reporting contacts.
2. Check contacts, HTTPS canonical locations, and expiry timestamp against [RFC 9116](https://www.rfc-editor.org/rfc/rfc9116.html). Resolve conflicts against an approved source. Update affected copies and links together.
3. Verify the served well-known response, advertised aliases, content type, and field values with [release validation](../sos-release-validation/SKILL.md). Compare public output with intended source. Record expiry and unresolved discrepancies.
4. Route vulnerability reports through the approved private channel. Use [contribution triage](../sos-contribution-triage/SKILL.md) for issues suitable for public intake.
