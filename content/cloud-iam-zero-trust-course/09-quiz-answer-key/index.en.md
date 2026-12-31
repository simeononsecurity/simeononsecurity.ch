---
title: "Cloud IAM and Zero Trust Quiz Answer Key"
date: 2026-10-10
lastmod: 2026-10-11
toc: true
draft: false
description: "Score the Cloud IAM and Zero Trust quiz, review each reason, and route missed topics back to the course lessons."
genre: ["Cloud Security", "Identity and Access Management", "Zero Trust"]
tags: ["cloud IAM quiz answer key", "zero trust quiz answers", "least privilege assessment", "AWS IAM", "Azure RBAC", "Google Cloud IAM"]
cover: "/img/cover/cloud-iam-quiz-answer-key.webp"
coverAlt: "A scored cloud identity quiz with reviewed allow, deny, and teardown decisions."
coverCaption: "Score the attempt and correct each missed reason."
---

[Return to the Cloud IAM and Zero Trust Quiz](/cloud-iam-zero-trust-course/07-quiz/)

**Open this key after saving all ten answers and reasons.** Preserve the first attempt. Record each correction separately.

## Answer Key

1. **B.** Trust defines who or which workload receives the identity session.
2. **C.** Exact federation claims and short sessions remove the stored cloud key.
3. **C.** An applicable explicit deny overrides the allow.
4. **C.** Effective access depends on the full request and all applicable layers.
5. **C.** Emergency access exists for recovery and stays separate from routine work.
6. **B.** Zero trust evaluates the request around the resource and current context.
7. **B.** Impersonation creates an escalation path when the target identity has more privilege.
8. **C.** The lab avoids long-lived keys and client secrets.
9. **B.** Tracking windows and missing log sources limit the inference.
10. **C.** Verified absence closes the lab.

## Score and Review

| Score | Next action |
|---|---|
| **9 to 10** | Start the capstone |
| **7 to 8** | Revisit each missed lesson and correct the reason before the capstone |
| **0 to 6** | Repeat Lessons 1 through 6, rebuild the decision records, and retake the quiz |

For a score of 7 or 8, retake a clean copy after recording every correction. Start the capstone only after the retest reaches 9 out of 10.

## Troubleshooting

- **Two answers looked close:** select the choice which includes full policy context and verification.
- **Provider terms blurred together:** return to the identity-model comparison table.
- **Your lab result differed:** record provider version, permissions, hierarchy controls, and error text.

## Verify Your Review

- [ ] The score uses the saved first attempt
- [ ] Every missed item links to a lesson
- [ ] Provider terms stay distinct
- [ ] Revised answers explain the deciding fact

## Next Steps

For an access-policy miss, write the principal, target resource, requested action and applicable policy layers. Compare the effective decision with your original answer. For a live lab result, retain the provider's recorded action and decision separately from the simulator's predicted result.

Complete the [Cloud IAM and Zero Trust Capstone](/cloud-iam-zero-trust-course/08-capstone/). Keep the quiz score and corrections with the submission.
