---
name: sos-disclosure-maintenance
description: "Maintain the public SimeonOnSecurity security.txt and vulnerability-reporting guidance. Use for expiry, canonical routes, approved reporting contacts, and consistency across served copies."
---

# Maintain responsible-disclosure information

Read [rule 31](../../../.clinerules/31-public-contact-and-contributions.md) for public disclosure maintenance and report handling.

1. Compare [SECURITY.md](../../../SECURITY.md), the [root file](../../../static/security.txt), the [well-known source](../../../static/.well-known/security.txt), and the [rewrite target](../../../static/well-known/security.txt). Trace the effective route in [the redirects file](../../../static/_redirects). Record expected public routes and approved reporting contacts.
2. Check contact fields, HTTPS canonical locations, and the expiry timestamp against [RFC 9116](https://www.rfc-editor.org/rfc/rfc9116.html). Resolve any conflicting values against an approved source. Coordinate changes to the applicable copies and links.
3. Verify the served well-known response, advertised aliases, content type, and field values with [release validation](../sos-release-validation/SKILL.md). Compare the public response with the intended source and record expiry and any unresolved discrepancy.
4. Route actual reports through the approved private channel. For an issue that is suitable for normal public intake, use [contribution triage](../sos-contribution-triage/SKILL.md).
