# AI Collaboration Implementation Course

Use [sos-build-course](../.agents/skills/sos-build-course/SKILL.md) to edit the
hub (`content/ai-collaboration-course-start/index.en.md`) or nine implementation
lessons (`content/articles/ai-collaboration-*/index.en.md`). Skip certification
domain weights and quiz-bank requirements for this non-certification course.

## Synthetic Lab

Use [sos-course-lab-validation](../.agents/skills/sos-course-lab-validation/SKILL.md)
for the synthetic archive, fixtures and learner instructions.

- After editing `static/downloads/ai-collaboration-lab/`, rebuild
  `static/downloads/ai-collaboration-lab.zip` without `__pycache__`.
- Run `python3 -m unittest discover -s static/downloads/ai-collaboration-lab -v`.
  Separately test the extracted ZIP before publishing.
- The checker verifies only consistency and hashes against a supplied base.
  Exclude identity, approval, live Cloud permissions and runtime deletion from
  its claims. Mixed-track repository requirement copies are snapshots without
  Confluence authority.

## Review Boundaries

- Save rollback evidence outside the detached worktree before running
  `git worktree remove`. Verify translated steps keep the evidence capture
  and worktree removal in that order.
- CODEOWNERS accepts one matching owner among several. Numeric thresholds
  establish no business roles. Label procedural role checks explicitly.
- Jira transition restrictions govern the actor and cannot enforce two-owner
  approval. Jira Free lacks configurable permission schemes. Confluence Free
  lacks content restrictions. Check current official plan docs before revising
  dependent exercises.

## Authoring and Rendering

Use small patches. Heredocs exceeding the 12,000-character shell input limit
fail before writing. Reuse validated covers unless a new pipeline is explicitly
required.

Record cognitive levels separately from reader headings.

| Section | Level |
|---|---|
| Terms and Key Takeaways | Remember and Understand |
| Setup and worked procedures | Apply |
| Evidence and comparison tables | Analyze |
| Control choices and rollback decisions | Evaluate |
| Exercises and capstone records | Create |

Separate expected reasoning from observed tenant results. Local unit tests
never replace live access-denial tests. After course-wide renders, verify
navigation and parse JSON-LD objects on all ten pages.

## Practical Depth

- Preserve the shared export-service scenario across both tracks.
- Between setup and verification, give every lesson a worked workflow beyond
  a control checklist. Include a distinct artifact, evidence interpretation,
  failure diagnosis and completion check.
- Run executable examples against a freshly extracted archive. Label proposed
  outcomes as expected until the sandbox produces evidence.
- Beside candidate edits, explain why the requirement's `approved` schema
  field alone never establishes owner approval.
