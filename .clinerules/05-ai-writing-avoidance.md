# AI Writing Avoidance (Anti-Pattern Rules)

Apply these word and phrase checks alongside `03-content-writing-style.md` to all
site content, including articles, guides, course pages, practice-test reasoning
strings and prose in templates or partials. Rule 03 governs structure, em dashes,
semicolons and emphasis. These checks target signs of unedited LLM output.

For the prose review, use
[sos-write-article](../.agents/skills/sos-write-article/SKILL.md) on articles
and guides, [sos-build-course](../.agents/skills/sos-build-course/SKILL.md) on
lessons and quiz explanations, or
[sos-write-writeup](../.agents/skills/sos-write-writeup/SKILL.md) on writeups.
Use [sos-article-readability](../.agents/skills/sos-article-readability/SKILL.md)
when assigning a separate reader pass for clarity and skimmability.

## Banned Constructions

Reject these patterns across topics and formats.

| Pattern | Correction |
|---|---|
| "Not just X, but also Y" | Write two plain sentences. |
| "In today's fast-paced / ever-evolving world…" | Delete the opener. |
| "It remains to be seen…" | Commit to a claim or drop the sentence. |
| "Imagine a world where…" | Start with the real situation. |
| "X is not alone in…" | State the fact directly. |
| Stacked hedges like "may possibly perhaps" | Use at most one permitted hedge. |
| Announced conclusions | Never open or close with "In conclusion," "In summary," "In closing," "To summarize," or "Moreover, in this article we…" |

## Banned Words and Phrases

Exclude these words and phrases throughout content except in direct quotes,
code samples and precise technical uses below.

```
can, may, just, that, very, really, literally, actually, certainly, probably,
basically, could, maybe, delve, embark, enlightening, esteemed, shed light,
craft, crafting, imagine, realm, game-changer, unlock, discover, skyrocket,
abyss, not alone, in a world where, revolutionize, disruptive, utilize,
utilizing, dive deep, tapestry, illuminate, unveil, pivotal, intricate,
elucidate, hence, furthermore, however, harness, exciting, groundbreaking,
cutting-edge, remarkable, remains to be seen, glimpse into, navigating,
landscape, stark, testament, in summary, in conclusion, moreover, boost,
skyrocketing, opened up, powerful, inquiries, ever-evolving
```

### Why each category matters

- **Vague modal filler** (`can, may, could, might, perhaps, probably, basically,
  actually, just, very, really, literally, certainly`) weakens claims. Supply concrete
  facts or delete empty sentences.
- **AI hype vocabulary** (`game-changer, unlock, revolutionize, groundbreaking,
  cutting-edge, powerful, skyrocket, boost, disruptive, exciting, remarkable`) sounds
  promotional. Give a measurement or describe the function directly.
- **Pseudo-academic filler** (`hence, furthermore, moreover, thus, elucidate,
  intricate, pivotal, testament, stark, illuminate, tapestry, navigating,
  landscape`) adds length without information. Delete or rewrite.
- **Metaphor clusters** (`delve, dive deep, embark, craft, tapestry, realm,
  abyss, glimpse into`) lose meaning through overuse. Say what readers will do, learn or see.

## Additional Formatting Rules

- Reserve asterisks for rule 03 emphasis. Use `**` only for required bold,
  e.g. first key terms, bullet lead-ins and introductory exam weights.
  Avoid arbitrary mid-sentence bold.
- Omit hashtags everywhere, including social post endings.
- Keep Markdown out of plain text. Never fence prose or insert `---` rules in article bodies.

## Metaphors and Clichés

Replace figurative language with plain facts unless using established technical terms.
Avoid clichés such as

- "low-hanging fruit"
- "move the needle"
- "double down"
- "connect the dots"
- "at the end of the day"
- "think outside the box"

## Generalizations

Never open or support claims with sweeping statements about "all organizations,"
"every developer," "most users," or "the industry." Ground every claim in a specific
scenario, statistic or named technology.

## Self-Review Checklist

Before finalizing any content, verify all seven conditions.

1. No em dashes anywhere.
2. No banned words outside listed exceptions.
3. No sentences starting with "In conclusion," "Moreover," or "It is important to note."
4. No asterisks beyond rule-03-sanctioned bold and italics.
5. No hashtags.
6. No "not just X, but also Y" constructions.
7. Every hedge has a specific source or fact. Delete unsupported claims.

## Technical Uses of Otherwise Banned Words

Preserve established technical nouns naming the requested subject or an exact component.
For example, `agent harness` names software around a model in an agent harness comparison.
Ban promotional verbs such as "harness the power". Define technical terms, use only
where necessary and check remaining prose against the list.
