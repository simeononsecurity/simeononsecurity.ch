# Practice-Test Question Generation Logic

Model standard generated banks (`static/quiz-dicts/<examdict>.json`) on SecOT+ and SecAI+
and their generator sources where available.

- Build certification courses with [sos-build-course](../.agents/skills/sos-build-course/SKILL.md).
- Update or audit banks and runtime mappings with [sos-quiz-bank-maintenance](../.agents/skills/sos-quiz-bank-maintenance/SKILL.md).

Inspect the active layout and bank before choosing schema checks. General Security+
uses different answer keys from SY0-801. CCNA omits `reasoning`. Preserve legacy
reader compatibility unless asked to migrate.

## Question Bank JSON Schema

Use a flat JSON array of objects with exactly these keys.

```json
{
  "question": "Which term or concept best matches this description: \"...\"?",
  "answers": { "A": "...", "B": "...", "C": "...", "D": "..." },
  "correctanswer": "A",
  "reasoning": "... This concept falls under the <Domain> domain of the <Exam> exam."
}
```

- Provide exactly four options keyed `A`, `B`, `C`, `D`.
- Set `correctanswer` to one letter in `answers`.
- Restate the correct mapping and name the domain in one or two `reasoning` sentences.
- Write with `json.dump(bank, f, indent=2, ensure_ascii=False)`.

## Generator Pattern

Keep the Python script `tools/generate_<exam>_practice_test.py` small and self-contained.

1. Start with `random.seed(1337)` for reproducibility.
2. In the `DATA` dictionary, map each official domain name to a triple-quoted block
   with one `term :: definition` per line. Aim for 38 to 42 concepts per domain.
3. Set the scenario persona constant `ROLE`, e.g. `"OT cybersecurity engineer"` or `"AI security engineer"`.
4. Implement these helpers.

| Helper | Responsibility |
|---|---|
| `parse_block(block)` | Split a domain block into `(term, definition)` pairs. |
| `letter(i)` | Return `"ABCD"[i]`. |
| `make_question(question, correct_text, distractors, reasoning)` | Shuffle four options, assign A through D and compute the correct letter. |
| `build_bank(domains, role)` | Emit all three styles for every concept. |
| `main()` | Write JSON. |

### Append SecOT+ Concepts

Run `python3 tools/generate_secotplus_objective_additions.py` from the repository root to append missing SOT-001 questions. The script keeps existing items in order and skips prompts already present. Check two fresh copies of the input bank for identical output, then run the script on an updated copy and verify zero added questions.

### Regenerate the CySA+ CS0-004 bank

Run `python3 tools/generate_cysa_cs0_004_practice_test.py` from the repository root.
The generator keeps concept blocks under numbered CS0-004 objectives and adds
one applied analyst decision for each objective. Keep confusable definitions
in the same distractor group. Generate two outputs with `--output` and compare
their bytes with `static/quiz-dicts/cysaplus004dict.json`. Check the V4 route and
the legacy CS0-003 route against their own banks.

## The Three Question Styles (per concept)

Pair each correct answer with three plausible exam distractors from sibling concepts
in the same domain. Sample matching terms or definitions with
`random.sample(other_terms, 3)` or `random.sample(other_defs, 3)`.

- **T1, description to term**. `"Which term or concept best matches this description: \"<definition>\"?"` Offer terms.
- **T2, term to description**. `"Within the <Domain> domain, what best describes <Term>?"` Offer definitions.
- **T3, scenario to term**. `"As a <ROLE>, you encounter something described as \"<definition>\". Which term applies?"` Offer terms.

Per domain, ~40 concepts × 3 styles yield ~120 questions. Require at least 100 per domain.

## Validation (run before committing the bank)

- Total count: `jq 'length' static/quiz-dicts/<examdict>.json`
- No broken correct answers (must print `0`):
  `jq '[.[]|select(.answers[.correctanswer]==null)]|length' static/quiz-dicts/<examdict>.json`
- No em dashes anywhere (must print `0`): `grep -c "—" static/quiz-dicts/<examdict>.json`
- Spot-check per-domain counts add up to the total and each domain is >= 100.

### General practice banks

- Preserve the bank's existing answer-key casing and the order of retained questions.
  Keep one defensible answer per prompt. Before removing repeats, compare their
  keyed answers and explanations. After deduplication, check that numbered
  objective references still match the original set.
- Use `{{< quiz-bank-count "netplusdict" >}}` where a course hub states a
  question count. Verify the count against the bank fetched by the linked quiz.
- Use one `$quizBank` in the legacy layout for `quiz_jsonld.html` and the
  same-origin `data-bank` URL. Keep Submit disabled until the bank loads.
  Verify the loading announcement and retry on an HTTP error and an empty bank.
- Parse the rendered FAQPage object and compare each sampled question with
  its keyed answer. Append reasoning when present. Match answer-key casing
  exactly and verify structured answers for banks that omit reasoning.

## Versioned Objective Reviews

A short objective review uses one original scenario per numbered objective.
The Linux+ XK0-006 review keeps its own route and bank beside the general
Linux+ recall quiz. It adds a NetworkManager terminology scenario. The PenTest+
PT0-003 defensive review adds two scenarios for classifying supplied tool
records. Keep the extra scenarios after the objective set and keep
`objective_count` equal to the number of objectives. Check the displayed bank
total against the loaded JSON. Treat the review as a diagnostic sample. Use the official
outline and course crosswalk for subordinate topics and hands-on tasks.

Keep four plausible choices and one defensible answer. Include the exam code,
objective number and domain in the feedback. Check every mapping against
the named outline and the linked lesson. Test both outcomes, completion,
restart and load recovery in the rendered review. Verify the general bank
still loads from its original route.

Defensive reviews in `layouts/section/exam-objective-review.html` set
`objective_review.defensive_scope: true` and name the exact `coverage_unit`.
Use the outline's numbering in feedback. A domain-only blueprint uses domain
numbers. Keep questions to decisions based on supplied records, authorization,
control review and remediation. Check the rendered scope text and compare an
ordinary review with its earlier output after edits to the shared layout.
The CEH review includes additional cryptography scenarios for defensive advisory
response and client trust-anchor retirement. Keep its nine-domain count
separate from the question total. The shared layout displays the total from the
loaded bank. Check the CEH hub and practice listing whenever the total changes.

## Writing the Concept Definitions

Prose and questions share `term :: definition`. Follow the spare style in `03-content-writing-style.md`.

- Start with a lowercase noun phrase ("a safety procedure that...", "software that...").
- Use one clause without em dashes or semicolons.
- Identify each term uniquely so T1/T3 have one defensible answer.

## Security+ SY0-801 Scenario Bank

Handwrite the SY0-801 bank in `static/quiz-dicts/secplus801dict.json`. Exempt this bank from concept generation
and per-domain minimums. Keep `secplusdict.json` available as General Security+ practice
without exam-version claims.

- Keep the four-key schema. Start `reasoning` with the mapped objective number.
  Explain why the action fits stated constraints better than plausible alternatives.
- Cover every official objective. Distribute questions by published domain weights.
- Write original workplace decisions. Exclude disguised definitions and recalled exam items.
  Review every item's constraints and key before publication.
- Load the SY0-801 bank from the same origin. Serialize the JSON-LD object with
  `jsonify | safeJS` to avoid deeply quoted strings. Show explanations for correct and incorrect answers.
  After layout or script changes, test both outcomes, completion, restart and load failure.
