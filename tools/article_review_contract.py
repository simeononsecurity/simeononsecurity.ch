"""Validate the article reviewer manifest and review evidence."""

import json
import re
import subprocess
from functools import cache
from pathlib import Path, PurePosixPath

import yaml


MANIFEST = ".agents/workflows/article-review.yaml"
COMPLIANCE = "instruction-compliance"
VERDICTS = {"APPROVE", "CHANGES REQUIRED", "UNVERIFIED"}
COMPLIANCE_STATUSES = {"FOLLOWED", "MISSED", "UNVERIFIED", "NOT APPLICABLE"}
FINDING_FIELDS = ("severity", "impact", "location", "evidence", "correction")
REQUIREMENT_FIELDS = ("job_id", "requirement_id", "source", "expected", "evidence", "status")
SLUG = re.compile(r"[a-z0-9][a-z0-9-]*\Z")
ROUTE_PART = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9._/-]*\Z")
MODEL_SELECTOR = re.compile(
    r"[a-zA-Z0-9][a-zA-Z0-9._/-]*(?::[a-zA-Z0-9._-]+)?(?:#[a-zA-Z0-9._-]+)?\Z"
)
JOB_ID = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,127}\Z")
SHA = re.compile(r"(?:[a-f0-9]{40}|[a-f0-9]{64})\Z")


class ReviewError(ValueError):
    """The supplied configuration, action or evidence fails the contract."""


def require(condition, message):
    if not condition:
        raise ReviewError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def mapping(value, name):
    require(isinstance(value, dict), f"{name} must be an object")
    return value


def unique_slugs(value, name, *, allow_empty=False):
    require(isinstance(value, list) and (value or allow_empty), f"{name} must be a list")
    require(all(isinstance(x, str) and SLUG.fullmatch(x) for x in value),
            f"{name} must contain identifiers")
    require(len(value) == len(set(value)), f"{name} contains duplicate identifiers")
    return value


def git(root, *args):
    result = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, encoding="utf-8"
    )
    require(result.returncode == 0, f"Git {args[0]} failed: {result.stderr.strip()}")
    return result.stdout


def commit(root, ref):
    sha = git(root, "rev-parse", "--verify", "--end-of-options", f"{ref}^{{commit}}").strip()
    require(SHA.fullmatch(sha), f"Invalid commit for {ref}")
    return sha


def read_tree(root, revision, path):
    return git(root, "show", f"{revision}:{path}")


def skill_path(skill):
    return f".agents/skills/{skill}/SKILL.md"


def role_paths(manifest, role_id):
    role = manifest["roles"][role_id]
    paths = [skill_path(role["skill"]), manifest["policy"]]
    if role_id == COMPLIANCE:
        paths.append(manifest["compliance_policy"])
    paths.extend(f".clinerules/{rule}" for rule in role.get("rules", []))
    return paths


def exact_route(value):
    value = mapping(value, "route")
    require(set(value) == {"endpoint", "model"}, "A route needs endpoint and model")
    endpoint, model = value["endpoint"], value["model"]
    require(isinstance(endpoint, str) and ROUTE_PART.fullmatch(endpoint)
            and isinstance(model, str) and MODEL_SELECTOR.fullmatch(model),
            "Invalid endpoint or model")
    return value


def route_model_leaf(selector):
    return re.split(r"[:#]", selector.rsplit("/", 1)[-1], maxsplit=1)[0].casefold()


def route_matches(expected, route, *, strict=False):
    if strict:
        return expected == route
    model = expected["model"]
    if "endpoint" in expected:
        # Keep the original matching rules for runs pinned to older manifests.
        leaf = route["model"].rsplit("/", 1)[-1]
        return expected["endpoint"] == route["endpoint"] and model in (route["model"], leaf)
    leaf = route_model_leaf(route["model"])
    model = model.casefold()
    return leaf == model or leaf.startswith(model + "-")


def route_bindings(manifest, value):
    bindings = mapping(value, "local route map")
    require(set(bindings) <= manifest["routes"].keys(), "Local route map contains an unknown model alias")
    routes = {alias: exact_route(route) for alias, route in bindings.items()}
    require(len({(route["endpoint"], route["model"]) for route in routes.values()}) == len(routes),
            "Local route map repeats an exact endpoint and model")
    return routes


def load_manifest(root, revision=None):
    @cache
    def read(path):
        if revision is not None:
            return read_tree(root, revision, path)
        return (root / path).read_text(encoding="utf-8")

    manifest = mapping(yaml.safe_load(read(MANIFEST)), "manifest")
    version = manifest.get("version")
    require(type(version) is int and version in (1, 2), "Unsupported manifest version")
    require(version == 2 or revision is not None, "Use a model-only manifest in the current checkout")
    require(manifest.get("workspace") == "general" and manifest.get("profile") == "reviewer",
            "The article workflow expects the general text workspace and reviewer profile")
    for key in ("matrix", "policy", "compliance_policy", "execution_policy"):
        value = manifest.get(key)
        require(nonempty(value) and re.fullmatch(r"[a-zA-Z0-9_./-]+\.md", value)
                and not value.startswith("/") and ".." not in PurePosixPath(value).parts,
                f"Invalid {key} path")
        read(value)

    limits = mapping(manifest.get("limits"), "limits")
    require(set(limits) == {"rounds", "minutes", "dispatches", "remediations"}
            and all(type(value) is int and value > 0 for value in limits.values()),
            "Limits need positive integers for rounds, minutes, dispatches and remediations")

    routes = mapping(manifest.get("routes"), "routes")
    unique_slugs(list(routes), "route names")
    if version == 1:
        pairs = [(value["endpoint"], value["model"]) for value in map(exact_route, routes.values())]
        require(len(set(pairs)) == len(pairs), "Routes repeat an endpoint/model pair")
    else:
        for alias, route in routes.items():
            mapping(route, alias)
            require(set(route) == {"model"} and isinstance(route["model"], str)
                    and re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", route["model"]),
                    f"{alias} must declare a public model name without a deployment endpoint")
    groups = mapping(manifest.get("route_groups"), "route groups")
    unique_slugs(list(groups), "route group names")
    for name, group in groups.items():
        group = unique_slugs(group, f"{name} routes")
        require(3 <= len(group) <= 4 and set(group) <= set(routes),
                f"{name} needs a primary and two or three distinct approved backups")
        require(len({routes[key]["model"] for key in group}) == len(group),
                f"{name} must use distinct models")

    roles = mapping(manifest.get("roles"), "roles")
    unique_slugs(list(roles), "role IDs")
    require(COMPLIANCE in roles, "Instruction compliance role is missing")
    skills = []
    for role_id, role in roles.items():
        mapping(role, role_id)
        unique_slugs([role.get("skill")], f"{role_id} skill")
        group = role.get("route_group")
        require(isinstance(group, str) and group in groups, f"{role_id} has no approved route group")
        unique_slugs(role.get("evidence"), f"{role_id} evidence")
        require("article" in role["evidence"] or role_id == COMPLIANCE,
                f"{role_id} needs article evidence")
        rules = role.get("rules", [])
        require(isinstance(rules, list)
                and all(isinstance(rule, str) and re.fullmatch(r"\d+-[a-z0-9-]+\.md", rule)
                        for rule in rules), f"{role_id} rules must be numbered rule filenames")
        for path in role_paths(manifest, role_id):
            read(path)
        skills.append(role["skill"])
    require("job-traces" in roles[COMPLIANCE]["evidence"], "Compliance needs job traces")
    matrix_text = read(manifest["matrix"])
    require("## Reviewer matrix\n" in matrix_text, "Cannot find the reviewer matrix")
    matrix_text = matrix_text.split("## Reviewer matrix\n", 1)[1].split("\n## ", 1)[0]
    matrix_skills = re.findall(r"^\| [^|]+\| \[([a-z0-9-]+)\]\(\.\./[^)]+/SKILL\.md\)", matrix_text, re.M)
    require(len(matrix_skills) == len(skills) and len(set(skills)) == len(skills)
            and set(matrix_skills) == set(skills), "Manifest roles must match the reviewer matrix")

    workflows = mapping(manifest.get("workflows"), "workflows")
    unique_slugs(list(workflows), "workflow names")
    covered = set()
    for name, workflow in workflows.items():
        mapping(workflow, name)
        selected = unique_slugs(workflow.get("roles"), f"{name} roles", allow_empty=name == "focused")
        require(set(selected) <= set(roles) - {COMPLIANCE}, f"{name} has invalid specialist roles")
        checks = unique_slugs(workflow.get("checks"), f"{name} checks")
        require("goal" in checks, f"{name} must check the run goal")
        covered.update(selected)
    require(covered == set(roles) - {COMPLIANCE}, "Every specialist needs a workflow")
    return manifest


def article_paths(root, revision, bundle, locale):
    require(re.fullmatch(r"content/articles/[a-zA-Z0-9][a-zA-Z0-9_.-]*", bundle),
            "Use a single content/articles/<bundle> path")
    require(SLUG.fullmatch(locale), "Use a site locale such as en or es")
    paths = [f"{bundle}/index.{locale}.md"]
    if locale != "en":
        paths.append(f"{bundle}/index.en.md")
    for path in paths:
        require(git(root, "ls-tree", revision, "--", path).startswith(("100644 blob ", "100755 blob ")),
                f"Expected a committed article file at {path}")
    return paths


def json_result(text):
    require(nonempty(text), "The worker returned no review result")
    value = text.strip()
    if value.startswith("```json\n") and value.endswith("\n```"):
        value = value.removeprefix("```json\n").removesuffix("\n```")
    return mapping(json.loads(value), "review result")


def validate_audit_checks(value, audit_refs):
    checks = mapping(value, "audit checks")
    require(set(checks) == set(audit_refs), "Define audit checks for each assigned audit reference")
    for reference, requirements in checks.items():
        mapping(requirements, reference)
        unique_slugs(list(requirements), f"{reference} requirement IDs")
        require(all(nonempty(text) for text in requirements.values()),
                f"{reference} needs approved instructions for each requirement")
    return checks


def validate_review(text, *, snapshot, revision, role, required_evidence, audit_refs, audit_checks=None):
    report = json_result(text)
    require(report.get("snapshot") == snapshot and report.get("role") == role,
            "Review does not identify the assigned snapshot and role")
    verdict = report.get("verdict")
    require(isinstance(verdict, str) and verdict in VERDICTS, "Invalid review verdict")
    require(nonempty(report.get("scope")), "The review must state inspected scope")
    checks = mapping(report.get("checks"), "review checks")
    require(all(nonempty(value) for value in checks.values()), "Review checks need observations")
    missing = report.get("unverified")
    require(isinstance(missing, list) and all(nonempty(item) for item in missing),
            "Review must list unverified checks")
    findings = report.get("findings")
    require(isinstance(findings, list)
            and all(isinstance(item, dict) and all(nonempty(item.get(field))
                    for field in FINDING_FIELDS) for item in findings),
            "Findings need severity, impact, location, evidence and correction")
    require(verdict != "CHANGES REQUIRED" or findings, "Changes required needs an evidenced finding")
    require(verdict != "UNVERIFIED" or missing, "Unverified needs a stated evidence gap")
    if verdict == "APPROVE":
        require(not missing and set(required_evidence) <= set(checks),
                "Approval must cover every required check with no evidence gap")

    if role == COMPLIANCE:
        requirements = report.get("requirements")
        require(isinstance(requirements, list)
                and all(isinstance(item, dict) and all(nonempty(item.get(field))
                        for field in REQUIREMENT_FIELDS) for item in requirements),
                "Compliance rows need job ID, requirement ID, source, expected behavior, evidence and status")
        coverage = {(item["job_id"], item["requirement_id"]) for item in requirements}
        expected = {(job, requirement) for job, checks in (audit_checks or {}).items() for requirement in checks}
        states = {item["status"] for item in requirements}
        require(coverage == expected and len(requirements) == len(expected),
                "Report each assigned audit requirement exactly once")
        require({job for job, _ in coverage} == audit_refs.keys() and states <= COMPLIANCE_STATUSES,
                "Invalid compliance job or requirement status")
        if verdict == "APPROVE":
            require(not states & {"MISSED", "UNVERIFIED"},
                    "Compliance approval requires all assigned checks without a miss or gap")
        if verdict == "CHANGES REQUIRED":
            require("MISSED" in states, "Compliance changes required needs a missed requirement")
        if "UNVERIFIED" in states:
            require(bool(missing), "Summarize unverified compliance requirements")
        for item in requirements:
            item["job_id"] = audit_refs[item["job_id"]]
    report["revision"] = revision
    return report


def validate_checks(event, revision, expected):
    require(event.get("revision") == revision, "Checks must cover the current candidate")
    checks = mapping(event.get("checks"), "goal checks")
    require(set(checks) == set(expected), "Supply each configured check exactly once")
    for name, check in checks.items():
        mapping(check, name)
        require(check.get("status") in ("passed", "failed", "unverified")
                and nonempty(check.get("evidence")), f"{name} needs a status and evidence")
    return checks
