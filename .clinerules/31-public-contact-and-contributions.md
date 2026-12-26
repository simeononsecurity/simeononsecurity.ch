# Public Contact and Contribution Workflows

Use [sos-form-delivery](../.agents/skills/sos-form-delivery/SKILL.md) for contact
and signup delivery, [sos-disclosure-maintenance](../.agents/skills/sos-disclosure-maintenance/SKILL.md)
for security contacts and expiry, and
[sos-contribution-triage](../.agents/skills/sos-contribution-triage/SKILL.md)
for issues, pull requests, or guest submissions.

- The [contact page](../content/contactus/index.html) uses Netlify Forms.
  Check the static form name and field names, then the hosted registration and
  rendered hidden `form-name` when provider evidence is available. The
  [signup partial](../layouts/partials/mailerlite.html) sends to a separate
  provider. Check the owning recipient before claiming delivery. Use synthetic
  fixtures for local checks and obtain authorization before submitting to a live provider.
- Check the public security contact against [SECURITY.md](../SECURITY.md),
  all tracked `security.txt` copies, and the well-known rewrite in
  [`static/_redirects`](../static/_redirects). Verify expiry and approved
  contact details before publishing a change. Route sensitive reports to the
  private channel described in the security policy.
- Use [CONTRIBUTING.md](../CONTRIBUTING.md) and the existing intake templates.
  Record the owning page or workflow, source revision, and scoped evidence.
  Draft public replies and require authorization before sending them or acting
  on a contribution.
