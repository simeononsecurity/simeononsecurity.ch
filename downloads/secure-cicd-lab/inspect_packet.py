"""Inspect synthetic course fixtures. This does not verify a signature."""

from hashlib import sha256
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parent
PROVENANCE_FIXTURES = (
    "sample-provenance.json",
    "sample-provenance-wrong-source.json",
    "sample-provenance-multiple-subjects.json",
    "sample-provenance-wrong-subject-digest.json",
)


def read(name: str) -> dict:
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def main() -> int:
    provenance_name = sys.argv[1] if len(sys.argv) == 2 else "sample-provenance.json"
    if len(sys.argv) > 2 or provenance_name not in PROVENANCE_FIXTURES:
        print("Usage: python3 inspect_packet.py [" + " | ".join(PROVENANCE_FIXTURES) + "]")
        return 2
    policy = read("release-policy.json")
    dependencies = read("sample-dependency-change.json")
    sbom = read("sample-sbom.cdx.json")
    scorecard = read("sample-scorecard.json")
    provenance = read(provenance_name)
    actual_digest = sha256((ROOT / policy["artifact"]).read_bytes()).hexdigest()
    named_subjects = [
        subject for subject in provenance["subject"] if subject["name"] == policy["artifact"]
    ]
    build = provenance["predicate"]["buildDefinition"]
    source = build["resolvedDependencies"][0]["uri"]
    inputs = build["externalParameters"]
    builder = provenance["predicate"]["runDetails"]["builder"]["id"]
    print("Direct version:", dependencies["before"]["direct"][0]["version"], "->", dependencies["after"]["direct"][0]["version"])
    print("New transitive package:", dependencies["after"]["transitive"][0]["name"])
    print("SBOM component count:", len(sbom["components"]))
    print("Scorecard fixture:", scorecard["check"], scorecard["score"])
    checks = {
        "digest": len(named_subjects) == 1
        and actual_digest == named_subjects[0]["digest"].get("sha256"),
        "source": source == policy["source_repository"],
        "ref": inputs["ref"] == policy["source_ref"],
        "workflow": inputs["workflow"] == policy["workflow"],
        "builder": builder == policy["builder_id"],
    }
    for name, passed in checks.items():
        print(f"{name}: {'MATCH' if passed else 'MISMATCH'}")
    if not all(checks.values()):
        print("HOLD: illustrative policy mismatch")
        return 1
    print("MATCH: illustrative fields align. Signature not verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
