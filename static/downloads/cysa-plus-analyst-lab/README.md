# CySA+ CS0-004 offline analyst lab

Extract the archive into a fresh folder and enter `cysa-plus-analyst-lab`. Use Python 3.10 or later. The exercise reads two supplied JSON files. It requires no network connection, packages, accounts, or credentials.

Open `case-open.json` first. Prepare the four evidence records below before running the checker.

| Domain | Record to prepare |
|---|---|
| Security Operations | Count unique events by producer and event ID. Record the duplicate separately and explain why the same event ID from another producer still counts. |
| Vulnerability Management | Match the assessment to the deployed asset and build. State the current status and what evidence would authorize closure. |
| Incident Response and Management | Match the approval to the performed action and independently observed rule state. Flag a different account or an absent read-back. |
| Reporting and Communication | Count findings due at the cutoff. Divide those verified on time by all due findings. Report late and unverified findings separately. |

Run these checks and record each command, output, and exit code:

```text
python3 review_case.py case-open.json
python3 review_case.py case-verified.json
```

In PowerShell, use `py -3` in place of `python3` and read `$LASTEXITCODE` immediately after each command. In Bash or a POSIX shell, read `$?` immediately after each command.

## Expected results

| Check | Open case | Follow-up case |
|---|---|---|
| Unique events and duplicate deliveries | 3 unique, 1 duplicate | 3 unique, 1 duplicate |
| Deployed build | `AFFECTED` | `FIX EVIDENCE` |
| Containment | `UNCONFIRMED` | `VERIFIED` |
| Findings due | 3 due, 1 on time, 1 late, 1 unverified | 3 due, 1 on time, 2 late, 0 unverified |
| Checker exit code | 0 | 0 |

Both reports show one on-time verification out of three due findings. The follow-up closes the outstanding verification late. A successful checker exit means it read the fixture and produced a report. Use the assessment and containment rows to decide which actions still need evidence. The supplied records do not verify a live system or approve an incident closure.

For a negative check, save a separate copy of either case. Change the second delivery's `observed` field while keeping its producer and ID. Run the checker against the copy. Expect `CASE ERROR: conflicting records for identity/E17` and exit code 2. Keep both versions of the evidence for review.

In another copy of the open case, change only the deployment's build from `release-a` to `release-b`. The checker should report `UNASSESSED` because the clean record came from `test-worker`. Keep the assessment task open for `billing-worker`.
