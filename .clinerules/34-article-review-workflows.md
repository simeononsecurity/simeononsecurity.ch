# Article Review Workflow Execution

Use [sos-website-review](../.agents/skills/sos-website-review/SKILL.md) to
orchestrate a run from the [article workflow manifest](../.agents/workflows/article-review.yaml).
The manifest selects roles, evidence, approved model order, goal checks, and
run limits. The existing reviewer skills define the review procedure. Apply
[rule 32](32-website-review.md) to verdicts and
[rule 33](33-subagent-instruction-compliance.md) to delegated job evidence and
remediation. Keep the manifest in sync with the article reviewer matrix.

## Start and resume a run

Run the tool from a trusted repository checkout with PyYAML from
`tools/requirements.txt`. Use a trusted committed policy ref containing
the workflow setup. Keep untrusted candidate revisions as Git objects
for inspection. Give
the runner a committed base and candidate, one article bundle, one locale,
and a concrete acceptance goal.

```sh
python3 tools/article_review.py list
python3 tools/article_review.py start \
  --workflow practical-guide --policy-ref master --base HEAD^ --candidate HEAD \
  --article content/articles/ARTICLE_SLUG --locale en \
  --goal "Verify the reader completes the worked example using the stated prerequisites."
```

Choose the preset from the manifest. Use `--include ROLE` for applicable
article-type reviews, including `media-evidence` when a worked diagram is in
scope. Use `focused` with at least one inclusion for a targeted review. Run
a campaign preset once per article and translation once per target locale.
The runner adds instruction compliance after the selected specialists. Use
`--pin ROLE=ENDPOINT:MODEL` for a strict user pin on that assignment. Give the
full live model identifier for a pin.

## Resolve model routes locally

Record public model names and fallback order in the manifest. Keep deployment
endpoint aliases, hostnames, and provider-specific model IDs in host
configuration or ignored local run files. Keep runtime bindings out of Git.

A prepare action gives the requested model. Resolve the name against the
host's authorized live catalog and record the full endpoint and model in the
prepared event. Confirm the model family, workspace grant, privacy, and
budget before selecting a route. The runner matches the final segment of a
catalog ID to the public model name, allowing a hyphenated deployment suffix
after that name. A similar spelling alone does not establish model identity.

When the catalog uses opaque IDs or the same model has several endpoints,
supply an exact JSON binding to `start --route-map LOCAL_FILE` for each alias
you intend to bind. Unlisted aliases still follow live catalog resolution.
For example, a local binding for the manifest alias `qwen4` looks like this:

```json
{"qwen4": {"endpoint": "approved-local-route", "model": "deployment/model-123"}}
```

The runner stores the exact bindings in the ignored run state. It preserves
the manifest's fallback order and verifies every receipt against the
prepared endpoint and model. A strict role pin overrides the default routes
for that role.

### OpenCode with OpenRouter

After OpenRouter is configured in OpenCode, use `/models` to confirm
availability. OpenCode addresses an OpenRouter model as
`openrouter/publisher/model`. Use the complete selector when it is the
model ID exposed by the host. For exact local bindings and strict pins,
keep any OpenRouter suffix such as `:free` and any OpenCode `#variant`
in both the binding and the verified receipt.

| Manifest alias | OpenCode selector | Assigned backup |
|---|---|---|
| `deepseek-flash` | `openrouter/deepseek/deepseek-v4.1-flash` | Technical and reproducibility |
| `kimi-pro` | `openrouter/moonshotai/kimi-k3.1-pro` | Editorial and reader reviews |
| `glm53` | `openrouter/z-ai/glm-5.3:free` | Facts, sources, and freshness |
| `glm54` | `openrouter/z-ai/glm-5.4` | Translation |
| `gpt120` | `openrouter/openai/gpt-oss-120b` | Metadata and instruction compliance |
| `gemma4` | `openrouter/google/gemma-4-26b-a4b-it:free` | Rendered output and media evidence |
| `minimax-flash` | `openrouter/minimax/minimax-m3.1-flash` | Instruction and learning objectives |

Resolve these examples against the current catalog and workspace policy.
Keep the existing local choices first. Use only approved no-charge fallback
routes. Check availability and input and output pricing for the exact
variant, and record an unavailable route when no eligible option exists.

The default mode is read-only. Use `--mode revise` only when the user
authorizes edits and candidate commits. Keep each revised commit on the
authorized branch or worktree. Pass the new SHA to the runner. The manifest,
the reviewer skills, and the rules stay pinned to the original policy SHA.
A revision needs a fresh review round. All changes must stay within the
assigned article bundle. A repeated bundle tree stops progress until the
coordinator produces a new revision or reports the blocker.

Keep the state path returned by `start`. The default path is under
`reports/article-review/`, which Git ignores. The full report includes
approved excerpts, original briefs, and receipts. Keep those local and
summarize the required coverage and findings in the handoff. The runner
keeps Git revisions and audit job IDs local. Workers receive only opaque
snapshot and audit references, approved instructions, and approved evidence.

```sh
python3 tools/article_review.py next --state "$review_state"
python3 tools/article_review.py request --state "$review_state" --action "$review_action"
python3 tools/article_review.py record --state "$review_state" --event "$review_event_file"
python3 tools/article_review.py report --state "$review_state"
```

## Coordinator actions

Process the actions from `next` until the runner returns a terminal status.
The coordinator calls the host's approved backend tools directly. Submit only
authorized, sanitized evidence. Keep the runner and CI free of relay
credentials and network calls. Apply the repository's delegation policy for
workspace and profile grants, route advice, capacity, and tool permissions.

| Action | Coordinator input |
|---|---|
| `prepare` | Read the role skill and applicable companions at `policy_revision`. Inspect the candidate and collect revision-scoped evidence for each requested label. Check the live workspace, profile, route, capabilities, and context. Record `prepared` with the full verified route, approved scope, scoped role instructions, and approved evidence. |
| `submit` | Read the request with `request`. Submit its fields through the host's approved reviewer job tool. If the receipt is lost, recover by the same request ID before retrying. Record `submitted` as soon as the job ID is known. Queue independent roles where the live capacity and budget permit. |
| `poll` | Wait for terminal status. Verify the raw backend job record and each material finding against the candidate and its allowed evidence. Record `job` with the direct result, an independent verification summary, and a disposition for each numbered finding. |
| `remediate` | Verify each claimed miss against the original brief, skills, rules, and job trace. Prepare one targeted fresh replacement on a demonstrably stronger authorized model. Record `prepared` or `blocked` with the evidence. |
| `submit-remediation` and `poll-remediation` | Use the prepared reviewer request. For a production replacement in revise mode, the request supplies a scoped brief and route for the coordinator's authorized tool. Record the assigned job ID, then its raw receipt and coordinator recheck. The replacement reviewer returns the original role contract. |
| `reaudit` | Record `reaudit` to open a fresh compliance pass covering the replacement results and other active jobs. |
| `checks` | Run or inspect each configured check on the candidate. Record `checks` with per-check status and observations. |
| `revise` | Reconcile confirmed findings and failed checks. Make the smallest authorized correction. Record `revision` with the new committed SHA and any production job evidence. |

If a default route is unavailable, record `unavailable` only with a
verified route reason. When submission outcome is unknown, recover the
original request. An explicit pre-acceptance rejection requires
`"definitive": true` to advance from `submit`. Record `blocked` when
evidence, privacy, permissions, or a required capability prevents review.
A policy rejection ends the affected submission. Keep the original denial
with the local record.
A strict pin has one allowed route and yields `UNVERIFIED` if unavailable.
Leave confirmed misses open when a strict pin or unavailable capability
prevents an authorized stronger replacement. Read-only runs permit another
review of the same candidate and require edit authorization for a production
correction.

Read the exact role skill and applicable rules locally. Supply only
approved extracts or summaries of the procedures the reviewer needs.
Extract continuous passages from the candidate. Include complete procedures
and code fences in scope, including unchanged lines that affect the outcome.
Check the excerpt against the candidate and keep coordinator notes separate
from article text.
Keep full rule files, unpublished commit IDs, local paths, private
identifiers, and raw traces out of worker requests. For a compliance job,
prepare redacted evidence keyed by the plan's opaque audit references.
Add an `audit_checks` map for compliance preparation. Each audit reference
maps to distinct requirement IDs and approved descriptions, for example
`{"audit-1": {"source-attribution": "Distinguish article text from notes"}}`.
The coordinator verifies each row against the local originals.

The workflow uses text reviewer profiles. Supply observed browser, visual,
and source evidence from authorized checks when the role needs them. Mark
missing evidence `UNVERIFIED` if the reviewer needs direct access beyond the
approved inputs. Use only observed source passages for fact-checking and
apply the approved research workflow when collecting them. Keep browser
and render checks in the coordinator's workspace. Apply read-only safety
limits to technical and reproducibility reviews.

## Event and result fields

Every event takes the `action` ID from the current plan. A prepared example
uses the exact candidate SHA and role evidence labels.

```json
{
  "action": "ACTION_ID",
  "event": "prepared",
  "revision": "CANDIDATE_SHA",
  "route": {"endpoint": "LIVE_ENDPOINT", "model": "LIVE_MODEL_ID"},
  "scope": "Review the example and its published factual claims.",
  "instructions": "Compare each material claim with the supplied primary source passage.",
  "evidence": {"article": "Approved excerpt", "claim-sources": "Claim and source passages"}
}
```

- `unavailable` takes `cause` (`unavailable`, `capacity`, `context`,
  `provider`, or `timeout`) and `reason`. `blocked` takes `reason`.
- `submitted` takes `job_id`. `job` takes the raw `job` object and
  `verification` for a valid result. For each finding, add a
  `finding_dispositions` entry keyed by its 1-based position as a string.
  Each entry gives `status` (`confirmed`, `rejected`, or `unverified`)
  and `evidence`. Only confirmed findings reach the reviser. To reject a
  whole result, record `rejection` and its reason.
- Remediation `prepared` takes `revision`, `route`, `confirmed_miss`,
  `stronger_capability`, and the approved replacement `brief`. It uses
  the event-specific request ID and requires a separate verification before
  reauditing the replacement.
- `checks` takes `revision` and a `checks` map keyed by the requested check
  names. Each value has `status` (`passed`, `failed`, or `unverified`)
  and `evidence`. Match target render and translation leakage checks to
  [Hugo validation](../.agents/skills/sos-hugo-validation/SKILL.md) and
  [translation review](../.agents/skills/sos-translation-quality-review/SKILL.md).
- `revision` takes `revision` and an optional `production` array. Use the
  same array shape in `start --production`. Each entry includes the candidate
  `revision`, exact approved dispatch `brief`, and raw terminal `job` receipt.

Every specialist result gives `snapshot`, `role`, `verdict`, `scope`,
`checks`, `findings`, and `unverified` in JSON. The runner maps the returned
opaque snapshot to the local candidate SHA. Copy the exact role and snapshot
values from the worker request. Give each `checks` value and each `unverified`
entry as a nonempty plain string. The runner rejects objects in `unverified`.
Give each check a concrete observation. Give each finding `severity`, `impact`,
`location`, `evidence`, and `correction`. Approval requires all requested check
labels and no unverified items. For compliance, include `requirements` rows with
`job_id` set to an assigned opaque audit reference and `requirement_id`
set to the corresponding checklist ID. Include `source`, `expected`,
`evidence`, and the rule 33 `status`. Return one row for each checklist
entry. Review every assigned
production and reviewer job in scope. Verify the approved excerpts against
the original briefs, routes, skill revisions, tool history, and outputs locally.

The runner returns `passed` only when required reviews approve the current
candidate and every goal check passes. A read-only run returns
`changes_required` for verified corrections. Missing evidence, an exhausted
limit, or an unresolved remediation yields `needs_attention`. Keep pending
job IDs in the report. Resume the same state and request IDs for active
runs. Track any submitted reviewer jobs through terminal status if the workflow
deadline expires. Keep their IDs in the local report.

## Validate changes

Run `python3 tools/article_review.py validate` and
`python3 tools/test_article_review.py` when editing the manifest, matrix,
or runner. The agent-index workflow runs both checks without model calls.
