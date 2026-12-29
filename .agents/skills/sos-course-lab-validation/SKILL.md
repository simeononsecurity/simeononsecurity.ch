---
name: sos-course-lab-validation
description: "Verify SimeonOnSecurity offline course labs and downloadable fixtures from a fresh learner copy. Use for lab changes, ZIP packages, negative and positive fixtures, and lesson-to-capstone evidence checks."
---

# Verify an offline course lab

Use [rule 20](../../../.clinerules/20-noncertification-course-hubs-and-labs.md) for non-certification labs, [rule 17](../../../.clinerules/17-ai-collaboration-course.md) for the AI Collaboration lab, or [rule 19](../../../.clinerules/19-effective-ai-workflow-course.md) for Practical AI Workflow. Use [course authoring](../sos-build-course/SKILL.md) for lesson content.

1. Trace the lesson or capstone download to [its source under `static/downloads/`](../../../static/downloads/). Read learner steps, prerequisites, referenced files, expected outputs, and rubric. Identify what the lab proves locally and any separate live route.
2. Test maintained source in a fresh temporary copy. For linked ZIPs, inspect listings for missing, unsafe, or unexpected paths before extraction. Repeat tests in a separate fresh extraction of the exact archive. Compare distributed files with source and verify any published digests.
3. Run documented commands as a learner with stated prerequisites and synthetic fixtures. Use fresh copies for state changes. Compare supplied positive and negative outcomes, including exit codes and expected files. Separate local simulation from live service evidence.

   For example, run `verify_release.py` as the [Secure CI/CD lab](../../../static/downloads/secure-cicd-lab/README.md) directs. Check the documented pass message for the good fixture and mismatch message with exit code `1` for the tampered fixture.

4. Verify lesson and capstone links target the intended object. Compare instructions, expected results, and evaluation criteria for consistency. For routing changes, follow [Hugo validation](../sos-hugo-validation/SKILL.md) and check the rendered link and served object. Use [public file delivery](../sos-public-file-delivery/SKILL.md) for deployed filenames, redirects, headers, or bytes. Record tested files, fixture outcomes, exit codes, and unverified steps.
