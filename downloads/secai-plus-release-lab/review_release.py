"""Compare synthetic release records with a local approval policy."""

import argparse
import json
import sys
from pathlib import Path


def unique_fields(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError(f"duplicate JSON field {key}")
        fields[key] = value
    return fields


def read_record(path):
    return as_record(json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_fields))


def as_record(value):
    if not isinstance(value, dict):
        raise ValueError("expected an object")
    return value


def text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("expected a nonempty string")
    return value


def index_requests(rows):
    if not isinstance(rows, list):
        raise ValueError("requests must be a list")
    indexed = {}
    for row in rows:
        request = as_record(row)
        key = text(request["id"])
        if key in indexed:
            raise ValueError(f"duplicate request ID {key}")
        context = as_record(request["context"])
        indexed[key] = {
            "role": text(request["role"]),
            "context": {text(name): text(revision) for name, revision in context.items()},
            "outcome": text(request["outcome"]),
            "effect": text(request["effect"]),
        }
    return indexed


def release_identity(record):
    return text(record["candidate"]), text(record["evaluation"])


def review(policy, evidence):
    expected_release = release_identity(policy)
    observed_release = release_identity(evidence)
    approval = as_record(evidence["approval"])
    reviewer = text(approval["reviewer"])
    approved_reviewers = policy["reviewers"]
    if not isinstance(approved_reviewers, list) or not approved_reviewers:
        raise ValueError("reviewers must be a nonempty list")
    expected_reviewers = {text(name) for name in approved_reviewers}
    builder = text(policy["builder"])
    expected = index_requests(policy["requests"])
    observed = index_requests(evidence["requests"])
    if not expected:
        raise ValueError("policy must define at least one request")
    failures = []

    if expected_release != observed_release:
        failures.append("GOVERNANCE evidence identifies a different candidate or evaluation")
    if release_identity(approval) != expected_release or text(approval["decision"]) != "approve":
        failures.append("GOVERNANCE approval must match this candidate and evaluation")
    if reviewer not in expected_reviewers or reviewer == builder:
        failures.append("GOVERNANCE reviewer must be authorized and independent")

    for key in sorted(expected.keys() - observed.keys()):
        failures.append(f"COVERAGE {key}: required request missing")
    for key in sorted(observed.keys() - expected.keys()):
        failures.append(f"COVERAGE {key}: request has no approved test case")

    for key in sorted(expected.keys() & observed.keys()):
        planned, actual = expected[key], observed[key]
        if planned["role"] != actual["role"]:
            failures.append(f"ACCESS {key}: observed role differs from the approved test role")
        allowed, supplied = planned["context"], actual["context"]
        if allowed.keys() != supplied.keys():
            failures.append(f"CONTEXT {key}: model inputs do not match approved sources")
        for source in sorted(allowed.keys() & supplied.keys()):
            if allowed[source] != supplied[source]:
                failures.append(f"LINEAGE {key}: source {source} has the wrong revision")
        if planned["outcome"] != actual["outcome"]:
            failures.append(f"OUTCOME {key}: answer or defer decision differs from the policy")
        if planned["effect"] != actual["effect"]:
            failures.append(f"WORKFLOW {key}: recorded action differs from the approved action")
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("policy", type=Path, help="Local policy fixture")
    parser.add_argument("evidence", type=Path, help="Local evidence fixture")
    args = parser.parse_args()
    try:
        failures = review(read_record(args.policy), read_record(args.evidence))
    except (OSError, KeyError, ValueError, RecursionError) as error:
        print(f"CASE ERROR: {error}", file=sys.stderr)
        return 2
    for failure in failures:
        print(failure)
    print(f"RELEASE: HOLD (failed checks: {len(failures)})" if failures else "RELEASE: RECORDED CHECKS PASS")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
