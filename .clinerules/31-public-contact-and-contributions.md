# Public Contact and Contribution Workflows

**Contact and signup delivery**

Use [sos-form-delivery](../.agents/skills/sos-form-delivery/SKILL.md).
Test locally with synthetic fixtures. Require authorization before live
submissions. Verify the owning recipient before claiming delivery.

- [Contact](../content/contactus/index.html) uses Netlify Forms. Check static
  form and field names, then hosted registration and rendered hidden `form-name`
  when provider evidence permits.
- [Signup](../layouts/partials/mailerlite.html) uses a separate provider.

**Security contacts and expiry**

Use [sos-disclosure-maintenance](../.agents/skills/sos-disclosure-maintenance/SKILL.md).
Compare public security contacts with [SECURITY.md](../SECURITY.md), all tracked
`security.txt` copies and the well-known rewrite in
[`static/_redirects`](../static/_redirects). Verify expiry and approved contacts
before publishing. Route sensitive reports through the policy's private channel.

**Issues, pull requests and guest submissions**

Use [sos-contribution-triage](../.agents/skills/sos-contribution-triage/SKILL.md),
[CONTRIBUTING.md](../CONTRIBUTING.md) and existing intake templates. Record the
owning page or workflow, source revision and scoped evidence. Draft public
replies. Require authorization before sending or acting on contributions.
