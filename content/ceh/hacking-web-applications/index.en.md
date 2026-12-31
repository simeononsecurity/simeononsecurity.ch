---
title: "CEH v13: Hacking Web Applications"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Master hacking web applications for the EC-Council Certified Ethical Hacker (CEH v13) exam. Learn the OWASP Top 10, Burp Suite, broken access control, injection, LFI/RFI, XXE, and secure coding defenses."
genre: ["EC-Council CEH Course", "Ethical Hacking", "Penetration Testing", "Offensive Security", "Cybersecurity", "Network Security", "Security Testing", "Hacking Techniques", "CEH Certification", "Information Security"]
tags: ["CEH", "CEH v13", "ethical hacking", "EC-Council", "penetration testing", "hacking web applications", "offensive security", "cybersecurity", "hacking", "security testing"]
cover: "/img/cover/ceh-v13-hacking-web-applications-owasp-top-10.webp"
coverAlt: "An illustration of a computer screen showing code and web elements under attack, with visual effects like glowing cracks and arrows indicating vulnerabilities, set against a dark navy background."
coverCaption: "Master Hacking Web Applications for the CEH v13 Exam"
---

[Click Here to Return To the Certified Ethical Hacker (CEH v13) Course Page](/ceh-start/)

**Hacking Web Applications** targets the application layer in the **EC-Council CEH v13** course. This module covers the OWASP Top 10, request interception, and the secure coding practices that close these flaws. *Test web applications only against in-scope targets you are authorized to assess.*

The web server hosts the platform. The application is the custom code on top, and that is where most exploitable bugs live.

## The OWASP Top 10

The **OWASP Top 10** ranks the most critical web application risks.

| Risk | Example |
|------|---------|
| **Broken access control** | Reaching another user's data |
| **Injection** | SQL, command, and LDAP injection |
| **Cryptographic failures** | Weak or missing encryption |
| **Security misconfiguration** | Default settings, open admin |
| **Insecure design** | Flaws built into the logic |

## Intercepting Requests with Burp Suite

You sit between the browser and the server to read and modify traffic. **Burp Suite** is the standard proxy for this.

```text
1. Set the browser proxy to Burp (127.0.0.1:8080)
2. Capture a request in the Proxy tab
3. Send it to Repeater to modify and replay
4. Use Intruder to fuzz parameters
```

This reveals hidden parameters and lets you tamper with values the application trusts.

## Common Application Attacks

- **Broken access control** and **insecure direct object references (IDOR)** expose data by changing an ID in the request.
- **Command injection** runs OS commands through unsanitized input.
- **File inclusion** (LFI/RFI) loads local or remote files into the application.
- **XML external entity (XXE)** abuses XML parsers to read files or reach internal systems.

## Defenses

You remediate at the code level.

- **Validate and sanitize** all input on the server side.
- **Use parameterized queries** to stop injection.
- **Enforce access control** checks on every request.
- **Apply least privilege** to the application's database account.

## Prevent duplicate refunds from a webhook

A payment service retries a signed **webhook** after a timeout. Both deliveries contain the same event ID. A valid signature authenticates the message under the agreed key, but the second delivery still represents the same refund.

Bind the event to the correct **merchant account**, check the order state and refund amount, and record the event ID alongside the state change in one transaction. *The expected result for two deliveries is one refund and an audit record for each delivery.*

## Check tenant isolation and investigate unapproved executables

For a shared-tenant application, use only approved synthetic accounts and records. Verify that one tenant cannot read or modify another tenant's object by changing an identifier. Stop at the first cross-tenant exposure and report the evidence without browsing unrelated data.

For a suspected web shell, preserve the file metadata, hash, deployment history, process and request logs, and owner-approved host evidence. Compare against the released application package and change record. Quarantine or remove only under the incident plan, and verify the serving process and affected credentials afterward.

## Enforce account changes on the server

A support portal hides the refund button when an employee moves to a read-only role. The employee still has an active session. **Client-side controls** guide the user interface. The server must check the current permission, tenant, and order for each refund request.

For a **synthetic order**, expect the old session to lose refund privileges within the documented revocation window. Verify the denied decision in the audit record and the unchanged balance in the order ledger. *A hidden button supplies neither piece of evidence.*

## Check the web API response

A support agent needs an order status and delivery date. The **web API** returns both fields plus a private billing address hidden by the page. The browser has already received the address. Restrict response fields on the server by role, then check a synthetic order. The support response should contain only the two approved fields.

## Check whether a shared cache preserves account boundaries

The application team reviews an incident report for a portal with separate customer accounts. Its **origin logs** show account A was authorized for A’s export. The **shared cache log** records a later delivery of the same export to an account B session. No matching B request reached the origin. Which control needs attention?

**Treat the second delivery as an exposure.** A correct origin decision for A gives no evidence that the cached copy was safe to reuse. Ask the service owner to stop caching private exports and remove stored copies through the approved cache procedure. Preserve the request IDs, response policy, and affected account references in the incident record. [RFC 9111, caching sensitive information](https://www.rfc-editor.org/rfc/rfc9111.html#section-7.3)

**Check the repair report.** For synthetic accounts, expect each authorized user to receive only their own export, with no private export stored by the shared cache. Confirm public help pages still use their approved cache policy. Check the origin and intermediary records together before closing the finding.

## Review six application control results {#review-six-application-control-results}

A service owner receives the following results from an isolated training run. Each row has its own test identifier and named owner. Decide which controls passed and which require retest using the recorded results.

| Supplied record | Worked decision |
|---|---|
| W1: The browser hid the export button for a support role. The authorized service test recorded an access denial for the same role. | Confirm enforcement at the service boundary for this test. Keep the browser display and the server response as separate evidence. |
| W2: A test user signed in successfully. After sign-out, the identity provider reported successful revocation. A later protected application request still succeeded under the earlier session. | Keep session closure open. Have the application owner verify the application session invalidation and check both denied and authorized paths. |
| W3: The release log shows an unexpected input value was rejected. The database audit shows a business record changed under the same request reference. | Keep input handling open. Verify the rejected request leaves stored business state intact, then confirm ordinary accepted input still works. |
| W4: The portal recorded one approved test claim. The transaction ledger shows two committed adjustments for that same claim. | Open a business logic finding. Verify the service maintains one committed adjustment and retains an audit record for each delivery. |
| W5: A service inventory identifies the route and workload identity. A database audit records a write by that identity against a dataset its policy lists as read-only. | Assign the finding to the database and application owners. Check the effective workload permissions against the approved scope and verify permitted reads and denied writes. |
| W6: The service response contains a display label. The browser test records it as text. The same API's second consumer returned an extra field outside its approved response schema. | Keep the API data exposure finding open for the second consumer. Verify safe rendering and allowed fields for each consumer. |

Preserve the application, browser, and database records with their test references. Review each failed control with the responsible owner. The six records support distinct decisions about endpoint ownership, identity, authorization, input handling, stored state, and output. A pass in one row covers that row's observation.

## Next Steps

Go deep on the most famous injection flaw in [SQL Injection](/ceh/sql-injection/). Revisit the platform layer in [Hacking Web Servers](/ceh/hacking-web-servers/). Return to the [Certified Ethical Hacker (CEH v13) Course](/ceh-start/).
