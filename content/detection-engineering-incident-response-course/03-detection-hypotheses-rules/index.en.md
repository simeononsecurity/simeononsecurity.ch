---
title: "Detection Engineering: Hypotheses and Rules"
date: 2026-10-10
lastmod: 2026-12-31
toc: true
draft: false
description: "Turn a behavior hypothesis into portable detection logic, positive and negative tests, tuning criteria, and an operational runbook."
genre: ["Cybersecurity", "Detection Engineering", "Security Operations"]
tags: ["detection hypothesis", "Sigma rule", "rule testing", "false positive tuning", "security analytics", "SOC runbook"]
cover: "/img/cover/detection-hypotheses-rules.webp"
coverAlt: "A detection hypothesis moving through rule logic, test events, and analyst triage."
coverCaption: "Test behavior before sending alerts to analysts."
---

[Return to the Detection Engineering and Incident Response Course](/detection-engineering-incident-response-course-start/)

**A detection hypothesis predicts observable behavior.** A rule implements one part of the hypothesis in a specific data model.

## Define the Hypothesis

Use this sentence:

```text
When an Office process starts an encoded PowerShell command, the event deserves review because document-driven script execution is uncommon in the course environment and appears before persistence or outbound traffic in the scenario.

Treat the encoded-flag predicate as one signal, not a complete evasion detector. Attackers might use alternate PowerShell syntax, concatenate or transform the command, invoke another script host, or encode content without `-EncodedCommand`. Add a separate analytic for suspicious PowerShell children and script content, then replay those cases before claiming coverage.
```

Record five items:

- **Behavior:** Office parent starts PowerShell
- **Observable fields:** parent image, child image, command line, user, host, timestamp
- **Population:** managed Windows endpoints with process creation telemetry
- **Expected benign cases:** approved document automation and enterprise add-ins
- **Escalation evidence:** dropped script, scheduled task, suspicious DNS, or outbound connection

## Write Portable Logic

The example follows the official Sigma rule structure. Adapt field mappings before deployment.

```yaml
title: Office Process Starts Encoded PowerShell
id: 908e82a9-4f44-4f20-8da1-9e8af49fdb81
status: test
description: Detects an Office process starting PowerShell with an encoded command.
date: 2026-10-10
logsource:
  category: process_creation
  product: windows
detection:
  parent_office:
    ParentImage|endswith:
      - '\WINWORD.EXE'
      - '\EXCEL.EXE'
      - '\POWERPNT.EXE'
  child_powershell:
    Image|endswith:
      - '\powershell.exe'
      - '\pwsh.exe'
  encoded_flag:
    CommandLine|contains:
      - '-EncodedCommand'
      - '-enc '
  condition: parent_office and child_powershell and encoded_flag
falsepositives:
  - Approved document automation after environment review
level: high
```

**Status `test` matters.** The rule has not earned production status until telemetry mapping, replay tests, volume review, and analyst handling pass.

### Compare the two event formats

The investigation file and the five rule cases describe processes differently. Check one row from each before counting matches.

| Investigation field in `E-2003` | Rule field | Mapping decision |
|---|---|---|
| **`parent`** | `ParentImage` | The source gives a filename. The rule expects a path separator before the filename. |
| **`process`** | `Image` | The child name has the same limitation. Preserve the observed name and leave the directory unknown. |
| **`command_line`** | `CommandLine` | Retain the original string and record any truncation by the collector. |

Simply renaming the first two fields leaves the path checks unsatisfied. Use the supplied full-path cases to assess this draft. For a source with filenames alone, document a separate exact-name comparison and validate its results before counting coverage.

## Build Test Cases

| Test | Event shape | Expected |
|---|---|---|
| **Positive 1** | Word starts PowerShell with `-EncodedCommand` | Match |
| **Positive 2** | Excel starts `pwsh.exe` with `-enc` | Match |
| **Negative 1** | Software Center starts an approved PowerShell file | No match |
| **Negative 2** | Word starts a PDF viewer | No match |
| **Boundary** | Word starts PowerShell without an encoded flag | No match, then review whether separate logic covers the behavior |

## Run the Offline Rule Check

Download [the five test events](/downloads/detection-engineering-incident-response-course/rule-test-events.jsonl) and [the local checker](/downloads/detection-engineering-incident-response-course/check_rule_cases.py) into the same clean folder. The checker implements the three selections above with Python string comparisons. It does not parse Sigma YAML or validate a SIEM translation. Compare its field names and predicates with the YAML before running it.

```bash
python3 check_rule_cases.py rule-test-events.jsonl
```

Expected result: each named case prints `PASS`, the last line is `5/5 passed`, and the process exits zero. Both positive cases match. Both negatives and the boundary case do not match. Record the output, the mapping from `ParentImage`, `Image`, and `CommandLine` to the three Sigma selections, and a false-positive count of zero among the two negative cases.

If you have a SIEM translator or local Sigma test tool, run the same five cases there as an advanced check. Record its backend query, field mapping, observed results, and any difference from the offline predicate. **A valid YAML file or a passing predicate harness alone does not prove production detection behavior.**

### Check for a repeated test case

The checker requires **unique case names**. In the clean lab folder, create a second fixture without changing the source. This command uses only the first supplied teaching record.

```bash
python3 - <<'PY' && python3 check_rule_cases.py repeated-case-events.jsonl
from pathlib import Path

first_case = Path("rule-test-events.jsonl").read_text(encoding="utf-8").splitlines()[0]
with Path("repeated-case-events.jsonl").open("x", encoding="utf-8") as file:
    file.write((first_case + "\n") * 5)
PY
```

**Expected result:** the checker rejects the second record with `line 2: case names must be nonempty and unique` and exits with status **2**. The first case might print `PASS` before the error. Treat the run as invalid. Then repeat the original fixture and expect status **0** and `5/5 passed`. Check the distinct event shapes against the test table before accepting the result.

### Evaluate a proposed alert filter

The five test events check whether the rule matches the intended fields. To judge a proposed exception, you also need analyst decisions about real work. Use these **fictional review records** separately from the five test events and the incident timeline.

An application owner confirms eight routine jobs. Analysts flag four other alerts for investigation. The team proposes suppressing every alert from the automation account. The original five checker cases still pass.

| Reviewed activity | Alerts before filtering | Alerts after filtering |
|---|---:|---:|
| Approved jobs linked to verified run records | 8 | 0 |
| Same account, no matching approved run | 1 | 0 |
| Other accounts requiring investigation | 3 | 3 |

**Would you keep the filter?** Calculate the drop in alert volume and the share of investigation cases still visible. Use separate denominators. A case requiring review counts as an investigation case even when the analyst has yet to confirm an incident.

**Expected decision.** Reject the account-wide exception. Volume falls from 12 to 3, a 75% reduction. Analysts still see 3 of 4 investigation cases, or 75%. The missing case shares an account with the approved jobs but lacks evidence of an approved run.

**Retest a narrower exception.** Require a verified job identifier, approved workflow and matching run interval before suppressing a routine alert. If the run record is missing, keep the alert visible. Assign the exception to the rule owner and record a review date.

With complete records for all eight approved jobs, expect **four alerts** on replay. Now remove one approved job’s run record from the fictional review packet. Expect **five alerts**, including the job awaiting verification. Record the unmatched case separately from confirmed incidents.

## Define Operations

Every alert needs a short runbook:

1. Confirm host, user, parent, child, and command line.
2. Decode content in an isolated analysis workflow without execution.
3. Search for child processes, file writes, persistence, and outbound connections.
4. Compare the parent document hash and origin with approved software records.
5. Escalate when related persistence, identity misuse, or network activity appears.
6. Close as expected only when an owner and approved behavior record support the decision.

> **Expected Result:** another analyst knows which evidence to collect, which alternate explanations to test, and when to declare an incident.

## Troubleshooting

| Problem | Fix |
|---|---|
| **No positive events match** | Compare backend field names and case handling with the normalized schema |
| **The local checker reports a failure** | Confirm both downloaded files are unmodified and compare each field with the Sigma selections |
| **Approved scripts match** | Narrow the parent-child relationship or add a documented filter with an owner and review date |
| **The query is too expensive** | Filter on indexed parent and child fields before command-line terms |
| **Alert volume rises after an update** | Compare new parent paths, process names, and management software versions before broad suppression |

## Verify Your Work

- [ ] Hypothesis names behavior, population, and reason for review
- [ ] Rule status stays `test`
- [ ] Two positive and two negative tests exist
- [ ] The offline checker prints `5/5 passed` with a zero exit code
- [ ] Field mappings are recorded
- [ ] Runbook includes escalation and closure evidence
- [ ] Every suppression has an owner and review date

**Primary reference, checked 2026-10-10:** [Sigma rule structure and logsource guidance](https://sigmahq.io/docs/basics/rules.html).

## Next Steps

Continue to [Lesson 4: Triage and Scoping](/detection-engineering-incident-response-course/04-triage-scoping/). Use the alert as a starting point for an evidence search.
