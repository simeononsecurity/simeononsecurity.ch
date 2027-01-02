# Practical AI Workflow Course

Keep the beginner hub (`content/effective-ai-course-start/index.en.md`) and
13 numbered lessons (`content/articles/effective-ai-*/index.en.md`) separate
from rule 17's advanced AI Collaboration Implementation Course.
Exclude certification domain weights and quiz banks.

- Change the beginner course or align its tracks with [sos-build-course](../.agents/skills/sos-build-course/SKILL.md).
- Test the learner download with [sos-course-lab-validation](../.agents/skills/sos-course-lab-validation/SKILL.md).

## Shared Practice Lab

### Package and verify the starter

- After every change to `static/downloads/effective-ai-course-lab/`, rebuild
  `static/downloads/effective-ai-course-lab.zip` from this maintained source.
- Keep only `effective-ai-course-lab/` at archive root. Exclude `__pycache__` and `.pyc`.
- Extract into a fresh directory, compare files against source and run the untouched
  program and tests. Expect `Total tasks: 4` and two passing tests.

### Lesson 5 and capstone checks

- **Lesson 5**. Add `--status open|done` after the JSON path. Verify counts 4, 2 and 2,
  unchanged default output and nonzero exit for invalid status. Include the complete
  study-route answer key. Python 3.10 or later supports `str | None`.
- **Separate capstone**. Add `--format text|json` and keep the specification in `docs/capstone-requirements.md`.
  Run the complete answer key and tests on a fresh extraction. Verify default text
  `Total tasks: 4`, JSON counts `total` and `by_status`, empty input, missing status and invalid format.
- Run the capstone's extra-status example outside the extracted lab. Verify
  the exact typed counts `open: 1` and `deferred: 2` with `total: 3`, then
  check the default text output. Preserve the starter `tasks.json`. A matching
  sum alone does not establish correct status grouping.
- Grade the count-type exercise after JSON parsing. Require integer counts
  for the supplied case. Check that the boolean and string reports fail
  even though both parse as JSON.

## Lesson State

State the starting copy at each lesson opening. Announce resets before comparing
expected files or test counts.

- **Edited copy** for coding, context and verification.
- **Fresh starter** for delegation, bounded-loop examples and capstone.

### Commit ownership and setup

- Create a local baseline commit during setup.
- In repository context, create `AGENTS.md` and an optional `CLAUDE.md` pointer.
  Have the learner commit guidance. Record the platform-tested Python test command
  in `AGENTS.md`. On Windows use `py -3` if `python3` fails.
- Require clean `git status --short` before feature edits. Exclude agent commits from coding-agent task packets.

## Tracks and Evidence

| Track | Required evidence |
|---|---|
| Connected | Observe a coding-agent edit, MCP tool read and native worker or separate worker session. |
| Study | Mark unavailable actions as not run. Supply complete reference files. Apply the proposed patch manually and run local tests. |

- Never count browser reading as MCP execution.
- Include outcome, artifact, expected result, failure diagnosis, two short self-check questions
  and course navigation in every lesson. Separate expected examples from learner observations.
- Send the main session short worker reports with findings and evidence paths. Omit full transcripts.
- Start the bounded loop with a fresh starter and learner-created failing contract test.
  Follow with observed checks under a fixed action budget.
- For the bounded-loop pipeline example, use the completed lesson 5 files in a
  separate lab copy. Record the pipeline, Python, and `tee` exit statuses
  together. The reference result is `0 | 2 0` with `pipefail` off. Use the
  Python status and the invalid-choice diagnostic to grade the check.

## Media and Render Checks

- Inspect individual covers under `assets/img/cover/` for the hub and all 13 lessons.
  Run `tools/check_content_media.py --require-cover --generated` on all 14 pages.
- Render to a normal temporary destination. Verify generated paths, internal links,
  cover URLs and structured data before the scoped commit. Exclude renders and caches.
