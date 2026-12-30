# Article Review Workflow Execution

Use [sos-website-review](../.agents/skills/sos-website-review/SKILL.md) to
coordinate runs. The [article workflow manifest](../.agents/workflows/article-review.yaml)
selects roles, evidence, approved model order, goal checks and run limits.
Keep the manifest aligned with the article reviewer matrix. Reviewer skills
define procedures. Apply [rule 32](32-website-review.md) to verdicts and
[rule 33](33-subagent-instruction-compliance.md) to delegated evidence and remediation.

## Start and resume a run

Use a trusted checkout, PyYAML from `tools/requirements.txt` and a trusted
committed policy ref containing workflow setup. Inspect untrusted candidates
as Git objects. Supply committed base and candidate, one article bundle, one
locale and a concrete acceptance goal.

```sh
python3 tools/article_review.py list
python3 tools/article_review.py start \
  --workflow practical-guide --policy-ref master --base HEAD^ --candidate HEAD \
  --article content/articles/ARTICLE_SLUG --locale en \
  --goal "Verify the reader completes the worked example using the stated prerequisites."
```

- Choose a manifest preset. Add applicable article-type reviews via `--include ROLE`,
  including `media-evidence` for worked diagrams. Require at least one inclusion
  for targeted `focused` reviews.
- Run a campaign preset once per article and translation once per target locale.
  The runner adds instruction compliance after selected specialists.
- For a strict user pin on one assignment, supply the full live model ID in
  `--pin ROLE=ENDPOINT:MODEL`.

**Revision policy**

Default to read-only. Use `--mode revise` only with user authorization for edits
and candidate commits. Restrict changes to the assigned bundle and commits to
the authorized branch or worktree. Pass each new SHA to the runner for a fresh
review round. Keep manifest, reviewer skills and rules pinned to the original
policy SHA. A repeated bundle tree stops progress until the coordinator produces
a new revision or reports the blocker.

**Local state and handoff**

Keep the state path from `start` (default under Git-ignored `reports/article-review/`).
Keep the full report, approved excerpts, original briefs, receipts, Git revisions
and audit job IDs local. Summarize required coverage and findings in the handoff.
Send workers only opaque snapshot and audit references, approved instructions
and approved evidence.

## Resolve model routes locally

- Record public model names and fallback order in the manifest. Keep endpoint
  aliases, hostnames and provider-specific IDs in host config or ignored local
  run files. Exclude runtime bindings from Git.
- Resolve the prepare action's requested model against the host's authorized
  live catalog. Verify family, workspace grant, privacy and budget before route
  selection. Record full endpoint and model in the prepared event.
- The runner matches the catalog ID's final segment to the public model name,
  allowing a hyphenated deployment suffix. Similar spelling alone cannot verify model identity.
- For opaque IDs or multiple endpoints per model, supply exact JSON bindings
  via `start --route-map LOCAL_FILE` for each alias to bind. Unlisted aliases
  still use live catalog resolution. Example local binding for `qwen4` follows.

```json
{"qwen4": {"endpoint": "approved-local-route", "model": "deployment/model-123"}}
```

The runner stores exact bindings in ignored run state, preserves manifest
fallback order and checks every receipt against the prepared endpoint and
model. Strict role pins override default routes only for their assigned roles.

### OpenCode with OpenRouter

After configuring OpenRouter in OpenCode, confirm availability via `/models`. Use the complete
`openrouter/publisher/model` selector when the host exposes this ID. For exact
local bindings and strict pins, preserve OpenRouter suffixes such as `:free`
and OpenCode `#variant` in both binding and verified receipt.

| Manifest alias | OpenCode selector | Assigned backup |
|---|---|---|
| `deepseek-flash` | `openrouter/deepseek/deepseek-v4.1-flash` | Technical and reproducibility |
| `kimi-pro` | `openrouter/moonshotai/kimi-k3.1-pro` | Editorial and reader reviews |
| `glm53` | `openrouter/z-ai/glm-5.3:free` | Facts, sources, and freshness |
| `glm54` | `openrouter/z-ai/glm-5.4` | Translation |
| `gpt120` | `openrouter/openai/gpt-oss-120b` | Metadata and instruction compliance |
| `gemma4` | `openrouter/google/gemma-4-26b-a4b-it:free` | Rendered output and media evidence |
| `minimax-flash` | `openrouter/minimax/minimax-m3.1-flash` | Instruction and learning objectives |

Check examples against current catalog and workspace policy. Keep existing
local choices first. Allow only approved no-charge fallbacks. Check exact
variant availability and input and output pricing. Record route unavailability
when no eligible option exists.

**Resume the review using the saved state**

```sh
python3 tools/article_review.py next --state "$review_state"
python3 tools/article_review.py request --state "$review_state" --action "$review_action"
python3 tools/article_review.py record --state "$review_state" --event "$review_event_file"
python3 tools/article_review.py report --state "$review_state"
```

## Coordinator actions

Process `next` actions until terminal status. The coordinator calls approved
host backend tools directly. Submit only authorized, sanitized evidence.
Exclude relay credentials and network calls from runner and CI. Follow repo
delegation policy for workspace and profile grants, route advice, capacity
and tool permissions.

| Action | Coordinator steps |
|---|---|
| `prepare` | Read role skill and applicable companions at `policy_revision`. Inspect candidate and collect revision-scoped evidence per requested label. Check live workspace, profile, route, capabilities and context. Record `prepared` with full verified route, approved scope, scoped role instructions and approved evidence. |
| `submit` | Read the request with `request` and submit its fields through the host's approved reviewer job tool. Recover lost receipts by the same request ID before retrying. Record `submitted` as soon as the job ID is known. Queue independent roles where live capacity and budget permit. |
| `poll` | Wait for terminal status. Verify raw backend job record and each material finding against candidate and allowed evidence. Record `job` with direct result, independent verification summary and disposition per numbered finding. |
| `remediate` | Check each claimed miss against original brief, skills, rules and job trace. Prepare one targeted fresh replacement on a demonstrably stronger authorized model. Record `prepared` or `blocked` with evidence. |
| `submit-remediation` and `poll-remediation` | Use the prepared reviewer request. For production replacement in revise mode, the request supplies a scoped brief and route for the coordinator's authorized tool. Record assigned job ID, then raw receipt and coordinator recheck. Replacement reviewers return the original role contract. |
| `reaudit` | Record `reaudit` to open fresh compliance review of replacement results and other active jobs. |
| `checks` | Run or inspect each configured check on the candidate. Record `checks` with per-check status and observations. |
| `revise` | Reconcile confirmed findings and failed checks. Make the smallest authorized correction. Record `revision` with new committed SHA and any production job evidence. |

**Route failures and permissions**

- Record `unavailable` for a default route only with a verified reason.
  Recover the original request for unknown submission outcomes. An explicit
  pre-acceptance rejection requires `"definitive": true` to advance from `submit`.
- Record `blocked` when evidence, privacy, permissions or a required capability
  prevents review. Policy rejection ends the affected submission. Keep the
  original denial locally.
- A strict pin permits one route. If unavailable, return `UNVERIFIED`. Leave
  confirmed misses open if a strict pin or unavailable capability blocks
  authorized stronger replacement.
- Read-only runs permit another review of the same candidate. Production
  corrections require edit authorization.

**Worker evidence**

- Keep the run goal separate from each role's acceptance criteria. Give each
  reviewer only the checks supported by their assigned evidence. For example,
  a practitioner checks the recovery steps while the media reviewer checks
  the figure at its rendered width.
- Read exact role skill and applicable rules locally. Supply only approved
  extracts or summaries of needed procedures. Use continuous candidate passages
  with complete in-scope procedures and code fences, including unchanged lines
  affecting outcomes. Verify excerpts against the candidate. Separate coordinator
  notes from article text.
- Exclude full rules, unpublished commit IDs, local paths, private identifiers
  and raw traces from requests. For compliance, key redacted evidence by the
  plan's opaque audit references. Add an `audit_checks` map from each reference
  to distinct requirement IDs and approved descriptions, e.g.
  `{"audit-1": {"source-attribution": "Distinguish article text from notes"}}`.
  The coordinator verifies each row against local originals.
- Check the exact request against the live tool schema before submission.
  AgentRelay's reviewer profile currently limits `review_text` to 32,000
  characters. Share identical article excerpts by reference and omit unrelated
  fields. Keep complete required check values and supporting evidence under
  rule 33. Record an explicit pre-acceptance rejection when the request exceeds
  the limit.
- Use text reviewer profiles. Supply observed browser, visual and source
  evidence from authorized checks as each role requires. Keep browser and render checks in the
  coordinator's workspace. Mark missing evidence `UNVERIFIED` when direct access
  beyond approved inputs is necessary.
- Collect fact-checking passages through the approved research workflow.
  Use only observed source passages. Apply read-only safety limits to technical
  and reproducibility reviews.

## Event and result fields

Take every event's `action` ID from the current plan. For preparation, use the
exact candidate SHA and role evidence labels.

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

**Event contract**

- `unavailable` requires `cause` (`unavailable`, `capacity`, `context`,
  `provider` or `timeout`) and `reason`. `blocked` takes `reason`.
- `submitted` takes `job_id`. For valid results, `job` takes the raw `job`
  object and `verification`. Key `finding_dispositions` by each finding's
  1-based position as a string. Include `status` (`confirmed`, `rejected`
  or `unverified`) and `evidence` per entry. Send only confirmed findings to
  the reviser. To reject a whole result, record `rejection` and reason.
- Remediation `prepared` takes `revision`, `route`, `confirmed_miss`,
  `stronger_capability` and approved replacement `brief`. Use its event-specific
  request ID. Verify separately before reauditing the replacement.
- `checks` takes `revision` and a `checks` map keyed by requested check names.
  Give each value `status` (`passed`, `failed` or `unverified`) and `evidence`.
  Match target render and translation leakage checks to
  [Hugo validation](../.agents/skills/sos-hugo-validation/SKILL.md) and
  [translation review](../.agents/skills/sos-translation-quality-review/SKILL.md).
- `revision` takes `revision` and an optional `production` array. Use the same
  shape for `start --production`. Each entry requires candidate `revision`,
  exact approved dispatch `brief` and raw terminal `job` receipt.

**Specialist results**

- Return JSON with `snapshot`, `role`, `verdict`, `scope`, `checks`, `findings`
  and `unverified`. Copy role and snapshot exactly from the worker request.
  The runner maps opaque snapshot to local candidate SHA.
- Supply a concrete observation per check. Each `checks` value and `unverified` entry
  must be a nonempty plain string. The runner rejects objects in `unverified`.
  Each finding requires `severity`, `impact`, `location`, `evidence` and
  `correction`. Approval requires all requested check labels and no unverified items.
- For compliance, review every assigned production and reviewer job in scope.
  Return one `requirements` row per checklist entry. Set `job_id` to its assigned
  opaque audit reference and `requirement_id` to the matching checklist ID.
  Include `source`, `expected`, `evidence` and rule 33 `status`. Verify approved
  excerpts locally against original briefs, routes, skill revisions, tool
  history and outputs.

**Run status**

- Return `passed` only when all required reviews approve the current candidate
  and every goal check passes.
- Read-only runs return `changes_required` for verified corrections.
- Missing evidence, exhausted limits or unresolved remediation yield `needs_attention`.
- Keep pending job IDs in the report. Resume active runs with the same state
  and request IDs. Even after workflow deadline expiry, track submitted reviewer
  jobs to terminal status and retain their IDs in the local report.

## Validate changes

For manifest, matrix or runner edits, run `python3 tools/article_review.py validate`
and `python3 tools/test_article_review.py`. The agent-index workflow runs both
without model calls.
