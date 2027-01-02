#!/usr/bin/env python3
"""Review evidence in a synthetic CySA+ case."""

import argparse
from datetime import datetime
import json
from pathlib import Path
import sys


class EvidenceError(ValueError):
    """Report a case record that needs review before scoring."""


def alert_counts(deliveries):
    events = {}
    for record in deliveries:
        key = (record["producer"], record["event_id"])
        if key in events and events[key] != record:
            raise EvidenceError(f"conflicting records for {key[0]}/{key[1]}")
        events[key] = record
    return len(events), len(deliveries) - len(events)


def assessment_status(deployment, assessments):
    results = {
        row["result"]
        for row in assessments
        if (row["asset"], row["build"]) == (deployment["asset"], deployment["build"])
    }
    if not results:
        return "UNASSESSED"
    if results == {"affected"}:
        return "AFFECTED"
    if results == {"fixed"}:
        return "FIX EVIDENCE"
    return "REVIEW RESULTS"


def utc(value):
    return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")


def containment_status(approval, action, readback):
    if action is None or readback is None:
        return "UNCONFIRMED"
    approved_scope = (approval["request"], approval["account"], approval["control"])
    if (action["request"], action["account"], action["control"]) != approved_scope:
        return "UNCONFIRMED"
    if (readback["account"], readback["control"]) != approved_scope[1:]:
        return "UNCONFIRMED"
    if not utc(approval["time"]) <= utc(action["time"]) <= utc(readback["time"]):
        return "UNCONFIRMED"
    if action["result"] == "succeeded" and readback["state"] == "absent":
        return "VERIFIED"
    return "UNCONFIRMED"


def verification_counts(findings, cutoff):
    deadline = utc(cutoff)
    due = on_time = late = unverified = 0
    seen = set()
    for item in findings:
        if item["id"] in seen:
            raise EvidenceError(f"duplicate finding ID {item['id']}")
        seen.add(item["id"])
        if utc(item["due"]) > deadline:
            continue
        due += 1
        observed = utc(item["verified"]) if item["verified"] else None
        if observed is None or observed > deadline:
            unverified += 1
        elif observed <= utc(item["due"]):
            on_time += 1
        else:
            late += 1
    return due, on_time, late, unverified


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path, help="Local synthetic case JSON file")
    args = parser.parse_args()
    try:
        case = json.loads(args.fixture.read_text(encoding="utf-8"))
        unique, duplicates = alert_counts(case["alert_deliveries"])
        assessment = assessment_status(case["deployment"], case["assessments"])
        response = case["response"]
        containment = containment_status(
            response["approval"], response["action"], response["readback"]
        )
        due, on_time, late, unverified = verification_counts(
            case["findings"], case["report_cutoff"]
        )
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"CASE ERROR: {error}", file=sys.stderr)
        return 2
    print(f"ALERTS unique={unique} duplicate_deliveries={duplicates}")
    print(f"DEPLOYED BUILD: {assessment}")
    print(f"CONTAINMENT: {containment}")
    print(f"REMEDIATION due={due} on_time={on_time} late={late} unverified={unverified}")
    print("REPORT COMPLETE: record the decision and supporting evidence.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
