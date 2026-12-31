# Non-Certification Course Hubs and Offline Labs

Apply to new project courses outside certification prep and Practical AI Workflow.

- Write hubs, lessons and assessments with [sos-build-course](../.agents/skills/sos-build-course/SKILL.md).
- Verify offline fixtures, learner commands and downloadable archives with [sos-course-lab-validation](../.agents/skills/sos-course-lab-validation/SKILL.md).
- Check instructional sequence and assessment alignment with [sos-course-review](../.agents/skills/sos-course-review/SKILL.md).

## Course Hubs

- **Outline**. Use the leaf page `content/<course-slug>-start/index.en.md`.
  Link lessons back here. The current theme's section list skips the body of `_index.en.md`.
- **Rendered check**. Inspect hub HTML for audience, prerequisites, outcomes,
  lesson order and skills sections. A successful Hugo exit alone does not confirm the outline appears.
- **Course pages**. Keep lessons, labs, quizzes, capstones and keys together under
  `content/<course-slug>/<lesson-slug>/index.en.md`. Keep pages out of `content/articles/` to match
  other non-certification source layouts and rendered paths.
- **Localized hubs**. When a lesson is available only in English, link to its
  absolute English URL and identify the lesson language in the hub. Verify the
  destination in the English build and the outgoing link in the locale build.
- **Published moves**. Update every course link. Redirect both former URL forms.
  Check old and new URLs and the article listing in rendered output.

## Offline Labs

### Coverage and limits

For complete local paths, supply fixtures and an executable checker or simulator for
each assessed skill otherwise requiring a cloud account, SIEM, MCP server or external service.

- Label simulation boundaries. Never describe a local predicate checker as a full
  Sigma parser or a policy simulator as a live service test.
- Link the exact download from lesson and capstone. Require the capstone reference
  to distinguish local evidence from future production checks.
- Award only partial credit for paper plans when outcomes require observed simulator evidence.
  Local cleanup never proves deletion of live cloud objects.

### Safe fixture runs

- Reject input/output path collisions and existing evidence files before writing or removing files.
- Run every fixture on a fresh temporary local copy. Record expected and observed decisions
  and exit code. Check allow, deny, revocation and cleanup wherever claimed.
- Use a controlled clock for expiry and timeout boundaries. Check the last
  allowed state and the first denied state without waiting on the wall clock.
  Run the documented default command when adding another exercise mode.

## Cross-Page Consistency

### Learning path and assessment

- Follow lessons in order. Define terms before use and install tools before showing dependent commands.
  Provide working verification per supported platform. Label offline and live routes separately.
- Match every hub outcome and capstone rubric to collected evidence.
- Separate scored quiz questions from keys and capstone prompts from full reference decisions
  on distinct pages. Link keys only after attempt instructions.
- State pass thresholds, required core questions and correction or retest routes on both hub and assessment.

### Release and commit checks

- Before release, compare hub, lesson steps, quiz threshold, key, capstone rubric and reference answer.
  Apply rules such as an eight-question minimum consistently. Recheck rendered links after hub moves or fixture additions.
- Store course review sign-off JSON, source snapshots and validation reports only in temporary
  or ignored report paths. Exclude from Hugo `data/` and commits.
  Before committing, confirm `git ls-files data/course_release_signoffs` returns no files.
