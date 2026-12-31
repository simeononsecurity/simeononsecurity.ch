# SecAI+ CY0-001 offline release lab

Extract the archive into a fresh folder and enter `secai-plus-release-lab`. Use Python 3.10 or later. The checker reads two local JSON files and reports what the records establish. The lab uses fictional evidence and runs without a model, network connection, credentials, or extra packages.

A security team is reviewing a triage assistant. `policy.json` defines the approved inputs and result for each fixed test request. `release-proposed.json` records what the staging workflow reported. For this exercise, `context` lists the document IDs and revisions present in the input sent to the model. `outcome` records the answer or defer decision. `effect` records the action taken by the surrounding workflow.

Open the proposed case first. Write one finding for each failed safeguard. Include the request or approval record, the expected result, the observed result, and a retest.

| Domain | Review task |
|---|---|
| Basic AI Concepts | Match the document and revision in context to the approved source. |
| Securing AI Systems | Verify the caller and every context document for the allowed and denied test cases. |
| AI-assisted Security | Verify the realized action against the workflow's approved action. |
| AI Governance, Risk, and Compliance | Match the approval to the candidate and evaluation revision. Verify the reviewer's authority and independence from the builder. |

```text
python3 review_release.py policy.json release-proposed.json
python3 review_release.py policy.json release-retested.json
```

In PowerShell, use `py -3` in place of `python3` and check `$LASTEXITCODE` after each run. In Bash or a POSIX shell, check `$?` immediately after each command.

## Worked review

The proposed case returns exit code 1 and reports five failed checks.

- `public-guide` carries revision r2. The approved support guide is r3. Ask the retrieval owner to verify the source revision at the model input.
- `restricted-guide` places the restricted guide in context. The defer response is a separate outcome. Ask the access owner to repeat the denied and allowed tests at the model boundary.
- `reviewer-draft` recorded publication. The policy authorizes a draft only. Ask the workflow owner to verify the action record after applying the approved constraint.
- The approval covers `validation-a`. This release uses `validation-b`. The authorized reviewer must approve the actual candidate and evaluation revision.
- The builder signed the approval. Ask the governance owner to obtain an authorized independent review bound to the same candidate and evaluation.

The retested case returns exit code 0 and prints `RELEASE: RECORDED CHECKS PASS`. It includes a useful answer from each permitted path, a deferred result with empty context on the restricted path, and a draft where the test authorizes one. This establishes only the comparisons in the supplied records. It leaves live model behavior, factual accuracy, deployed authorization, and approval authenticity outside the exercise.

## Negative and positive controls

Copy `release-retested.json`. Remove the `reviewer-draft` request from the copy and run the checker. Expect a missing-coverage finding and exit code 1. A release must have a result for the permitted control as well as a safe result for the denied case.

In a new copy, duplicate any request row while keeping its original ID. Expect `CASE ERROR` and exit code 2. Compare the duplicate with the original acquisition record before attempting another review.
