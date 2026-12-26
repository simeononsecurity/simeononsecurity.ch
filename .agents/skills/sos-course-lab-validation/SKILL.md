---
name: sos-course-lab-validation
description: "Verify SimeonOnSecurity offline course labs and downloadable fixtures from a fresh learner copy. Use for lab changes, ZIP packages, negative and positive fixtures, and lesson-to-capstone evidence checks."
---

# Verify an offline course lab

Use [rule 20](../../../.clinerules/20-noncertification-course-hubs-and-labs.md) for non-certification labs, [rule 17](../../../.clinerules/17-ai-collaboration-course.md) for the AI Collaboration lab, or [rule 19](../../../.clinerules/19-effective-ai-workflow-course.md) for Practical AI Workflow. Use [course authoring](../sos-build-course/SKILL.md) for lesson content.

1. Trace the download from the lesson or capstone to [its source under `static/downloads/`](../../../static/downloads/). Read the learner steps, prerequisites, referenced files, expected outputs, and rubric. Identify what the exercise proves locally and any separate live route.
2. Test the maintained source in a fresh temporary copy. If the lesson links a ZIP, inspect the archive listing for missing, unsafe, or unexpected paths before extraction, then repeat from a separate fresh extraction of the exact archive. Check the distributed files against the source and verify published digests where the lab supplies them.
3. Run documented commands as a learner with the stated prerequisites and synthetic fixtures. Compare successful and negative outcomes where provided, including exit codes and expected files. Use fresh copies for tests that mutate state. Keep local simulation evidence separate from live service behavior.
4. Confirm the lesson and capstone link to the intended object and give consistent instructions, expected results, and evaluation criteria. If download routing changed, follow [Hugo validation](../sos-hugo-validation/SKILL.md) and check the rendered link and served object. Record the tested files, fixture outcomes, exit codes, and any step still unverified.

For example, the [Secure CI/CD lab](../../../static/downloads/secure-cicd-lab/README.md) directs learners to run `verify_release.py` with the good and tampered fixtures. Check the documented pass message for the former and the mismatch message and exit code `1` for the latter.

Use [public file delivery](../sos-public-file-delivery/SKILL.md) when checking the deployed download's filename, redirects, headers, or bytes.
