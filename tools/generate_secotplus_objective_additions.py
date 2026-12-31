#!/usr/bin/env python3
"""Append final SOT-001 objective concepts to the existing SecOT+ bank."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "static/quiz-dicts/secotplusdict.json"
ROLE = "OT cybersecurity analyst"

ADDITIONS = {
    "OT Systems and Safety Foundations": [
        ("Hazard identification", "recognizing sources of harm, such as stored energy or unexpected equipment motion, before work begins"),
        ("Critical infrastructure sector", "an industry whose disruption threatens essential services, such as water treatment or energy distribution"),
    ],
    "OT Risk Management": [
        ("Control acceptance criteria", "measurable conditions a safeguard must meet before its owner approves it for use"),
        ("Controls calendar", "a schedule that assigns dates or intervals for recurring safeguard reviews and tests"),
        ("Control maturity indicator", "a measure of how consistently an organization implements and manages a safeguard"),
    ],
    "OT Threat Intelligence": [
        ("Threat intelligence platform", "software that brings reports together, enriches indicators, and supports defensive analysis and sharing"),
        ("Volunteer intelligence source", "an independent contributor who shares observations without acting as the affected equipment vendor or an assigned response authority"),
    ],
    "OT Cybersecurity Architecture, Design, and Engineering": [
        ("Auditability", "the ability to reconstruct relevant actions and decisions from reliable records"),
        ("Interoperability", "the ability of systems or components to exchange information and operate together as intended"),
        ("OT firewall rule", "a documented traffic decision that defines allowed or denied sources, destinations, protocols, and directions across industrial zones"),
        ("Wireless management", "the approved configuration, monitoring, and access control of wireless services used in an OT environment"),
    ],
    "OT Security Operations": [
        ("Vulnerability validation", "confirming a suspected weakness with reliable evidence before assigning remediation work"),
        ("External device authorization", "an approval and inspection process for portable or third-party devices entering an OT environment"),
    ],
    "OT Incident Management": [
        ("Incident data collection plan", "a preapproved plan naming evidence sources, collection order, time references, roles, and storage"),
        ("Incident notification criteria", "defined conditions that trigger internal escalation or an assessment of required external reporting"),
    ],
}


def load_concepts(bank: list[dict]) -> dict[str, list[tuple[str, str]]]:
    concepts: dict[str, list[tuple[str, str]]] = {}
    pattern = re.compile(
        r"^(.*?) is best described as (.*)\. This concept falls under the (.*?) domain of the SecOT\+ exam\."
    )
    for item in bank:
        if not item["question"].startswith("Which term or concept best matches this description:"):
            continue
        match = pattern.match(item["reasoning"])
        if match:
            term, definition, domain = match.groups()
            concepts.setdefault(domain, []).append((term, definition))
    return concepts


def question_item(
    question: str, choices: list[str], correct: str, reasoning: str, rng: random.Random
) -> dict:
    rng.shuffle(choices)
    letters = "ABCD"
    answers = dict(zip(letters, choices))
    correctanswer = letters[choices.index(correct)]
    return {
        "question": question,
        "answers": answers,
        "correctanswer": correctanswer,
        "reasoning": reasoning,
    }


def build_additions(concepts: dict[str, list[tuple[str, str]]]) -> list[dict]:
    rng = random.Random(1337)
    output = []
    for domain, new_items in ADDITIONS.items():
        new_terms = {term.casefold() for term, _ in new_items}
        prior_items = [(term, definition) for term, definition in concepts.get(domain, []) if term.casefold() not in new_terms]
        siblings = prior_items + new_items
        if len(siblings) < 4:
            raise ValueError(f"Not enough in-domain distractors for {domain}")
        for term, definition in new_items:
            distractors = rng.sample([x for x in siblings if x[0] != term], 3)
            distractor_terms = [x[0] for x in distractors]
            distractor_definitions = [x[1] for x in distractors]

            q1 = f'Which term or concept best matches this description: "{definition}"?'
            reasoning = f"{term} is best described as {definition}. This concept falls under the {domain} domain of the SecOT+ exam."
            output.append(question_item(
                q1,
                [term, *distractor_terms],
                term,
                reasoning,
                rng,
            ))

            q2 = f"Within the {domain} domain, what best describes {term}?"
            output.append(question_item(
                q2,
                [definition, *distractor_definitions],
                definition,
                reasoning,
                rng,
            ))

            q3 = f'As an {ROLE}, you encounter something described as "{definition}". Which term applies?'
            output.append(question_item(
                q3,
                [term, *distractor_terms],
                term,
                reasoning,
                rng,
            ))
    return output


def main() -> None:
    bank = json.loads(BANK.read_text(encoding="utf-8"))
    if not isinstance(bank, list):
        raise ValueError("Expected the existing flat question array")
    concepts = load_concepts(bank)
    additions = build_additions(concepts)
    known_questions = {item["question"] for item in bank}
    fresh = [item for item in additions if item["question"] not in known_questions]
    if fresh:
        bank.extend(fresh)
        BANK.write_text(json.dumps(bank, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Added {len(fresh)} questions. Bank now has {len(bank)} questions.")


if __name__ == "__main__":
    main()
