"""Offline behavior tests for the article review runner."""

import argparse
import copy
import json
import shutil
import stat
import tempfile
import unittest
from pathlib import Path

import yaml

import article_review as runner
from article_review_contract import COMPLIANCE, MANIFEST, ReviewError, git, load_manifest, role_paths


ARTICLE = "content/articles/example-guide"
FINDING = {
    "severity": "high", "impact": "Reader cannot verify the result", "location": "Verification",
    "evidence": "There is no expected output", "correction": "State the expected output",
}


class ReviewWorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.root = Path(temp.name)
        cls.manifest = load_manifest(runner.ROOT)
        manifest = cls.manifest
        paths = {MANIFEST, manifest["matrix"], manifest["execution_policy"]}
        for role in manifest["roles"]:
            paths.update(role_paths(manifest, role))
        for path in paths:
            target = cls.root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(runner.ROOT / path, target)
        git(cls.root, "init", "--quiet")
        git(cls.root, "config", "user.name", "Article Review Fixture")
        git(cls.root, "config", "user.email", "article-review@example.invalid")
        git(cls.root, "config", "commit.gpgsign", "false")
        cls.source = cls.root / ARTICLE / "index.en.md"
        cls.source.parent.mkdir(parents=True)
        cls.source.write_text("# First revision\n", encoding="utf-8")
        (cls.source.parent / "index.es.md").write_text("# Ejemplo\n", encoding="utf-8")
        git(cls.root, "add", ".")
        git(cls.root, "commit", "-qm", "Fixture policy and first candidate")
        cls.first = git(cls.root, "rev-parse", "HEAD").strip()
        cls.source.write_text("# Second revision\n", encoding="utf-8")
        git(cls.root, "commit", "-qam", "Fix candidate")
        cls.second = git(cls.root, "rev-parse", "HEAD").strip()
        cls.source.write_text("# First revision\n", encoding="utf-8")
        git(cls.root, "commit", "-qam", "Return to first bundle")
        cls.repeated = git(cls.root, "rev-parse", "HEAD").strip()
        (cls.root / "unrelated.md").write_text("Outside scope\n", encoding="utf-8")
        git(cls.root, "add", "unrelated.md")
        git(cls.root, "commit", "-qm", "Unrelated change")
        cls.outside = git(cls.root, "rev-parse", "HEAD").strip()
        legacy = copy.deepcopy(manifest)
        legacy["version"] = 1
        for route in legacy["routes"].values():
            route["endpoint"] = "previous-local-route"
        (cls.root / MANIFEST).write_text(yaml.safe_dump(legacy), encoding="utf-8")
        git(cls.root, "commit", "-qam", "Fixture legacy policy snapshot")
        cls.legacy_policy = git(cls.root, "rev-parse", "HEAD").strip()

    def begin(self, *, role="beginner", workflow="focused", locale="en", mode="review", pin=(),
              route_map=None, policy_ref=None):
        self.counter = 0
        args = argparse.Namespace(
            policy_ref=policy_ref or self.first, candidate=self.first, base=self.first, article=ARTICLE,
            locale=locale, workflow=workflow, include=[role] if role else [], pin=pin,
            goal="Verify the instructions", mode=mode, purpose="test", orchestrator="codex",
            production=None, route_map=route_map,
        )
        self.run_state, self.config = runner.start(self.root, args)

    def plan(self):
        return runner.plan(self.run_state, self.config)

    def action(self, kind, role=None):
        return next(action for action in self.plan()["actions"]
                    if action["kind"] == kind and action.get("role") == role)

    def event(self, action, event, **fields):
        return runner.record(self.root, self.run_state, self.config, {
            "action": action["action"], "event": event, **fields,
        })

    def prepare(self, role, *, route=None, evidence=None):
        action = self.action("prepare", role)
        selection = action["route"]
        deployed = selection if "endpoint" in selection else {
            "endpoint": "fixture-local-route",
            "model": f"catalog/{selection['model']}-deployment",
        }
        audit_fields = {}
        if role == COMPLIANCE:
            audit_fields["audit_checks"] = {
                ref: {"assigned-evidence": "Use assigned evidence", "read-only": "Stay read-only"}
                for ref in action["audit_refs"]
            }
        self.event(
            action, "prepared", revision=runner.current_round(self.run_state)["revision"],
            route=route or deployed, scope="Review only the fixture example",
            instructions="Use the approved role rubric for expected results and missing inputs.",
            evidence=evidence if evidence is not None else {
                label: f"Verified fixture input for {label}" for label in action["required_evidence"]
            },
            **audit_fields,
        )
        request = runner.get_request(self.run_state, self.config, action["action"])
        self.assertIn("Use the approved role rubric", request["assignment"]["review_text"])
        self.assertIn(json.dumps(action["snapshot"]), request["task"])
        self.assertIn(f'"role": "{role}"', request["task"])
        self.assertEqual("Fill each requirements row separately" in request["task"], role == COMPLIANCE)
        self.assertNotIn(self.first, json.dumps(request))
        self.assertNotIn(str(self.root), json.dumps(request))
        return request

    def submit(self, role):
        self.counter += 1
        self.event(self.action("submit", role), "submitted", job_id=f"job-{self.counter}")
        return self.action("poll", role)

    def receipt(self, action, *, verdict="APPROVE", result=None, status="succeeded", **fields):
        role = action["role"]
        round_data = runner.current_round(self.run_state)
        report = {
            "role": role, "snapshot": runner.action_id(self.run_state, "snapshot"), "verdict": verdict,
            "scope": "Assigned fixture", "findings": [FINDING] if verdict == "CHANGES REQUIRED" else [],
            "checks": {label: "Observed in fixture" for label in self.config["roles"][role]["evidence"]},
            "unverified": ["Missing fixture evidence"] if verdict == "UNVERIFIED" else [],
        }
        if role == COMPLIANCE:
            report["requirements"] = [
                {"job_id": job, "requirement_id": requirement, "source": "Rule 33",
                 "expected": expected, "evidence": "Fixture tool trace",
                 "status": "MISSED" if verdict == "CHANGES REQUIRED" else "FOLLOWED"}
                for job, checks in round_data["roles"][COMPLIANCE][-1]["audit_checks"].items()
                for requirement, expected in checks.items()
            ]
        return {
            "id": action["job_id"], "status": status, **action["route"],
            "workspace": "general", "profile": "reviewer", "purpose": "test",
            "result": result if result is not None else json.dumps(report), **fields,
        }

    def complete(self, role, *, verdict="APPROVE"):
        self.prepare(role)
        action = self.submit(role)
        dispositions = {"1": {"status": "confirmed", "evidence": "Direct fixture proof"}} if verdict == "CHANGES REQUIRED" else {}
        self.event(action, "job", job=self.receipt(action, verdict=verdict),
                   verification="Checked fixture", finding_dispositions=dispositions)

    def checks(self, status="passed"):
        self.event(self.action("checks"), "checks", revision=runner.current_round(self.run_state)["revision"],
                   checks={key: {"status": status, "evidence": "Observed goal-check fixture"}
                           for key in self.run_state["checks"]})

    def test_manifest_covers_all_matrix_roles_and_translation_is_scoped(self):
        self.assertEqual(len(self.manifest["roles"]), 18)
        self.assertEqual(self.manifest["workflows"]["campaign"]["roles"],
                         ["beginner", "seo", "fact-check", "instructor", "mid-level", "expert"])
        with self.assertRaisesRegex(ReviewError, "non-English"):
            self.begin(workflow="translation", role=None)
        self.begin(workflow="translation", role=None, locale="es")
        self.assertEqual({action["role"] for action in self.plan()["actions"]}, {"translation-quality", "hugo-output"})
        self.assertIn("translation-leakage", self.run_state["checks"])

    def test_readonly_success_includes_audit_and_goal_checks(self):
        self.begin()
        self.assertEqual([item["role"] for item in self.plan()["actions"]], ["beginner"])
        self.complete("beginner")
        self.assertEqual(self.action("prepare", COMPLIANCE)["audit_refs"], {"audit-1": "job-1"})
        self.complete(COMPLIANCE)
        self.assertEqual(self.action("checks")["checks"], ["goal"])
        self.checks()
        self.assertEqual(self.plan()["status"], "passed")
        self.assertEqual(runner.plan(self.run_state, self.config, now=self.run_state["deadline"] + 1)["status"], "passed")

    def test_a_real_finding_stays_with_reviser_and_fallback_covers_unavailability(self):
        self.begin()
        first = self.action("prepare", "beginner")
        self.assertEqual(first["route"]["model"], "qwen3.5-4b")
        with self.assertRaisesRegex(ReviewError, "verified route"):
            self.event(first, "unavailable", cause="review_disagreement", reason="Model reported a finding")
        self.event(first, "unavailable", cause="capacity", reason="Catalog at capacity")
        self.assertEqual(self.action("prepare", "beginner")["route"]["model"], "qwen4-35b-a3b")
        self.complete("beginner", verdict="CHANGES REQUIRED")
        self.complete(COMPLIANCE)
        self.checks()
        self.assertEqual(self.plan()["status"], "changes_required")

    def test_worker_request_rejects_unpublished_refs_and_keeps_policy_local(self):
        self.begin()
        with self.assertRaisesRegex(ReviewError, "local Git identifiers"):
            self.prepare("beginner", evidence={
                "article": f"An unpublished Git ref {self.first[:12]}",
                "first-use-walkthrough": "Finished example",
            })
        action = self.action("prepare", "beginner")
        full_rule = (self.root / self.manifest["policy"]).read_text(encoding="utf-8")
        with self.assertRaisesRegex(ReviewError, "full policy document"):
            self.event(action, "prepared", revision=self.first,
                       route={"endpoint": "fixture-local-route", **action["route"]},
                       scope="Fixture", instructions=full_rule,
                       evidence={key: "Fixture evidence" for key in action["required_evidence"]})
        request = self.prepare("beginner")
        text = request["assignment"]["review_text"]
        self.assertNotIn(".clinerules/", text)
        self.assertNotIn(self.config["roles"]["beginner"]["skill"], text)
        stored = runner.current_round(self.run_state)["roles"]["beginner"][0]
        self.assertIn(".agents/skills/sos-beginner-reader/SKILL.md", stored["skill_and_rules"])

    def test_definitive_policy_block_does_not_queue_a_backup(self):
        self.begin()
        self.prepare("beginner")
        self.event(self.action("submit", "beginner"), "blocked", reason="Policy rejected payload")
        self.assertEqual(self.plan()["status"], "needs_attention")
        self.assertEqual(len(runner.current_round(self.run_state)["roles"]["beginner"]), 1)

    def test_revise_receives_only_coordinator_confirmed_findings(self):
        self.begin(mode="revise")
        self.prepare("beginner")
        action = self.submit("beginner")
        job = self.receipt(action, verdict="CHANGES REQUIRED")
        report = json.loads(job["result"])
        report["findings"].append({**FINDING, "location": "Unrelated note"})
        job["result"] = json.dumps(report)
        with self.assertRaisesRegex(ReviewError, "Verify every numbered review finding"):
            self.event(action, "job", job=job, verification="Missing dispositions")
        self.event(action, "job", job=job, verification="Verified against the candidate",
                   finding_dispositions={
                       "1": {"status": "confirmed", "evidence": "Missing in article"},
                       "2": {"status": "rejected", "evidence": "Outside the review scope"},
                   })
        self.complete(COMPLIANCE)
        self.checks()
        self.assertEqual(self.action("revise")["findings"], {"beginner": [FINDING]})

    def test_public_model_names_resolve_to_exact_catalog_receipts(self):
        self.begin()
        action = self.action("prepare", "beginner")
        self.assertEqual(action["route"], {"model": "qwen3.5-4b"})
        with self.assertRaisesRegex(ReviewError, "does not match"):
            self.prepare("beginner", route={
                "endpoint": "local-check", "model": "catalog/qwen3.5-14b",
            })
        prepared = self.prepare("beginner")
        poll = self.submit("beginner")
        self.assertEqual(poll["route"]["model"], prepared["model"])
        self.event(poll, "job", job=self.receipt(poll, endpoint="other-local-check"))
        self.assertEqual(self.plan()["status"], "needs_attention")

    def test_local_binding_pins_exact_endpoint_and_preserves_backup_order(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "routes.json"
            primary = {"endpoint": "local-first", "model": "catalog/opaque-first"}
            backup = {"endpoint": "local-second", "model": "catalog/opaque-second"}
            path.write_text(json.dumps({"qwen35": primary, "qwen4": backup}), encoding="utf-8")
            self.begin(route_map=path)
            action = self.action("prepare", "beginner")
            self.assertEqual(action["route"], primary)
            with self.assertRaisesRegex(ReviewError, "does not match"):
                self.prepare("beginner", route={**primary, "model": "opaque-first"})
            self.event(action, "unavailable", cause="capacity", reason="Primary at capacity")
            self.assertEqual(self.action("prepare", "beginner")["route"], backup)
            self.assertEqual(self.prepare("beginner")["endpoint"], backup["endpoint"])

    def test_older_manifest_and_saved_state_still_resume_exact_routes(self):
        self.begin(policy_ref=self.legacy_policy)
        self.run_state.pop("route_map")
        action = self.action("prepare", "beginner")
        self.assertEqual(action["route"], {"endpoint": "previous-local-route", "model": "qwen3.5-4b"})
        self.prepare("beginner")
        poll = self.submit("beginner")
        self.event(poll, "job", job=self.receipt(poll), verification="Verified exact older receipt")
        self.assertEqual(self.action("prepare", COMPLIANCE)["audit_refs"], {"audit-1": "job-1"})
        with self.assertRaisesRegex(ReviewError, "model-only manifest"):
            load_manifest(self.root)

    def test_catalog_backups_follow_existing_local_models(self):
        required = {
            "deepseek-v4.1-flash", "kimi-k3.1-pro", "glm-5.3", "glm-5.4",
            "gpt-oss-120b", "gemma-4-26b-a4b-it", "minimax-m3.1-flash",
        }
        manifest = self.manifest
        used = set()
        for role, config in manifest["roles"].items():
            group = manifest["route_groups"][config["route_group"]]
            self.assertEqual(len(group), 4, role)
            if role != "beginner":
                self.assertEqual(group[:3], ["qwen4", "qwen36", "gpt20"])
                used.add(manifest["routes"][group[-1]]["model"])
        self.assertEqual(used, required)

    def test_openrouter_variant_is_resolved_after_local_fallbacks(self):
        self.begin(role="fact-check")
        for model in ("qwen4-35b-a3b", "qwen3.6-35b", "gpt-oss-20b"):
            action = self.action("prepare", "fact-check")
            self.assertEqual(action["route"], {"model": model})
            self.event(action, "unavailable", cause="capacity", reason="Local route at capacity")
        action = self.action("prepare", "fact-check")
        self.assertEqual(action["route"], {"model": "glm-5.3"})
        free_route = {"endpoint": "openrouter", "model": "openrouter/z-ai/glm-5.3:free"}
        request = self.prepare("fact-check", route=free_route)
        self.assertEqual(request["model"], free_route["model"])
        poll = self.submit("fact-check")
        self.event(poll, "job", job=self.receipt(poll, model="openrouter/z-ai/glm-5.3"))
        self.assertEqual(self.plan()["status"], "needs_attention")

    def test_exact_pin_preserves_provider_suffix_and_opencode_variant(self):
        selector = "openrouter/z-ai/glm-5.3:free#fixture-variant"
        self.begin(role="fact-check", pin=(f"fact-check=openrouter:{selector}",))
        action = self.action("prepare", "fact-check")
        self.assertEqual(action["route"]["model"], selector)
        with self.assertRaisesRegex(ReviewError, "does not match"):
            self.prepare("fact-check", route={**action["route"], "model": "openrouter/z-ai/glm-5.3:free"})
        self.assertEqual(self.prepare("fact-check")["model"], selector)

    def test_strict_pin_has_no_substitution_or_fallback(self):
        self.begin(pin=("beginner=fixture-local-route:requested-model",))
        action = self.action("prepare", "beginner")
        self.assertTrue(action["strict_pin"])
        with self.assertRaisesRegex(ReviewError, "does not match"):
            self.prepare("beginner", route={"endpoint": "fixture-local-route", "model": "qwen4-35b-a3b"})
        self.event(action, "unavailable", cause="unavailable", reason="Requested model absent from catalog")
        self.assertEqual(self.plan()["status"], "needs_attention")
        self.assertEqual(runner.current_round(self.run_state)["reviews"]["beginner"]["report"]["verdict"], "UNVERIFIED")

    def test_resume_reuses_request_and_waits_for_the_same_job(self):
        self.begin()
        request = self.prepare("beginner")
        action = self.action("submit", "beginner")
        self.assertEqual(request["request_id"], f"test-{action['action']}")
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "state.json"
            runner.save_state(path, self.run_state)
            self.assertEqual(stat.S_IMODE(path.stat().st_mode), 0o600)
            self.run_state = runner.read_json(path)
        self.assertEqual(runner.get_request(self.run_state, self.config, action["action"]), request)
        with self.assertRaisesRegex(ReviewError, "definitive route rejection"):
            self.event(action, "unavailable", cause="timeout", reason="Submission response lost")
        poll = self.submit("beginner")
        with self.assertRaisesRegex(ReviewError, "Poll actions"):
            self.event(action, "submitted", job_id="duplicated")
        self.event(poll, "job", job=self.receipt(poll, status="running"))
        self.assertEqual(self.action("poll", "beginner")["job_id"], "job-1")
        with self.assertRaisesRegex(ReviewError, "does not belong"):
            self.event(poll, "job", job=self.receipt(poll, id="different"))
        self.event(poll, "job", job=self.receipt(poll), verification="Verified exact result")
        self.assertEqual(self.action("prepare", COMPLIANCE)["audit_refs"], {"audit-1": "job-1"})

    def test_invalid_result_and_wrong_revision_never_approve(self):
        self.begin()
        self.prepare("beginner")
        action = self.submit("beginner")
        self.event(action, "job", job=self.receipt(action, result="Malformed response"))
        self.assertIn("Invalid review result", runner.current_round(self.run_state)["roles"]["beginner"][0]["failure"])
        self.prepare("beginner")
        action = self.submit("beginner")
        job = self.receipt(action)
        stale = json.loads(job["result"])
        stale["snapshot"] = "stale-snapshot"
        job["result"] = json.dumps(stale)
        self.event(action, "job", job=job)
        self.assertEqual(self.action("prepare", "beginner")["route"]["model"], "qwen3.6-35b")

    def test_actual_route_change_and_missing_evidence_fail_closed(self):
        self.begin()
        with self.assertRaisesRegex(ReviewError, "every required label"):
            self.prepare("beginner", evidence={"article": "Only excerpt"})
        self.prepare("beginner")
        action = self.submit("beginner")
        self.event(action, "job", job=self.receipt(action, model="other-model"))
        self.assertEqual(self.plan()["status"], "needs_attention")

    def test_compliance_covers_every_job_and_preserves_revision(self):
        self.begin()
        self.complete("beginner")
        self.prepare(COMPLIANCE)
        action = self.submit(COMPLIANCE)
        job = self.receipt(action)
        report = json.loads(job["result"])
        report["requirements"] = report["requirements"][:1]
        job["result"] = json.dumps(report)
        self.event(action, "job", job=job)
        self.assertIn("each assigned audit requirement exactly once", runner.current_round(self.run_state)["roles"][COMPLIANCE][0]["failure"])
        self.assertEqual(self.action("prepare", COMPLIANCE)["audit_refs"], {"audit-1": "job-1"})

    def test_confirmed_compliance_miss_rechecks_stronger_replacement(self):
        self.begin()
        self.complete("beginner")
        self.complete(COMPLIANCE, verdict="CHANGES REQUIRED")
        action = next(item for item in self.plan()["actions"] if item["kind"] == "remediate")
        self.assertEqual(action["original_job"], "job-1")
        with self.assertRaisesRegex(ReviewError, "different, stronger model"):
            self.event(action, "prepared", revision=self.first, route=action["actual_route"],
                       confirmed_miss="Trace confirms missed check", stronger_capability="Verified", brief="Repeat check")
        replacement_route = {"endpoint": "fixture-local-route", **self.config["routes"]["qwen4"]}
        self.event(action, "prepared", revision=self.first, route=replacement_route,
                   confirmed_miss="Trace confirms missed check",
                   stronger_capability="Verified higher task coverage", brief="Repeat scoped check")
        self.event(self.action("submit-remediation"), "submitted", job_id="replacement")
        poll = self.action("poll-remediation")
        self.event(poll, "job", job=self.receipt({**poll, "role": "beginner"}),
                   verification="Verified replacement against original requirement")
        self.event(self.action("reaudit"), "reaudit")
        self.assertEqual(self.action("prepare", COMPLIANCE)["audit_refs"], {"audit-1": "replacement"})
        self.complete(COMPLIANCE)
        self.checks()
        self.assertEqual(self.plan()["status"], "passed")

    def test_strict_pin_stays_open_after_a_confirmed_compliance_miss(self):
        self.begin(pin=("beginner=fixture-local-route:qwen4-35b-a3b",))
        self.complete("beginner")
        self.complete(COMPLIANCE, verdict="CHANGES REQUIRED")
        self.assertEqual(self.plan()["status"], "needs_attention")
        self.assertIn("strict reviewer pin", self.plan()["reason"])

    def test_revision_invalidates_previous_approval_and_rejects_repeated_bundle(self):
        self.begin(mode="revise")
        self.complete("beginner")
        self.complete(COMPLIANCE)
        self.checks("failed")
        revise = self.action("revise")
        with self.assertRaisesRegex(ReviewError, "scoped bundle only"):
            self.event(revise, "revision", revision=self.outside)
        self.event(revise, "revision", revision=self.second)
        self.assertEqual(len(self.run_state["rounds"]), 2)
        self.assertNotEqual(self.action("prepare", "beginner")["action"], revise["action"])
        self.complete("beginner", verdict="CHANGES REQUIRED")
        self.complete(COMPLIANCE)
        self.checks()
        with self.assertRaisesRegex(ReviewError, "previously reviewed"):
            self.event(self.action("revise"), "revision", revision=self.repeated)

    def test_dispatch_round_and_time_limits(self):
        self.begin(mode="revise")
        manifest = copy.deepcopy(self.config)
        manifest["limits"]["dispatches"] = 1
        self.config = manifest
        self.prepare("beginner")
        self.assertEqual(self.action("submit", "beginner")["role"], "beginner")
        poll = self.submit("beginner")
        self.event(poll, "job", job=self.receipt(poll), verification="Verified")
        self.assertEqual(self.plan()["reason"], "Dispatch limit reached")
        self.begin(mode="revise")
        self.config = copy.deepcopy(self.config)
        self.config["limits"]["rounds"] = 1
        self.complete("beginner", verdict="CHANGES REQUIRED")
        self.complete(COMPLIANCE)
        self.checks()
        self.assertEqual(self.plan()["reason"], "Review round limit reached")
        self.begin()
        self.prepare("beginner")
        poll = self.submit("beginner")
        expired = runner.plan(self.run_state, self.config, now=self.run_state["deadline"])
        self.assertEqual(expired["reason"], "Run deadline reached")
        self.assertEqual(poll["job_id"], "job-1")

    def test_invalid_manifest_is_rejected(self):
        manifest = copy.deepcopy(self.manifest)
        manifest["route_groups"]["complex"] = ["qwen4", "qwen36"]
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source_paths = {MANIFEST, manifest["matrix"], manifest["execution_policy"]}
            for role in manifest["roles"]:
                source_paths.update(role_paths(manifest, role))
            for path in source_paths:
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(runner.ROOT / path, root / path)
            (root / MANIFEST).write_text(yaml.safe_dump(manifest), encoding="utf-8")
            with self.assertRaisesRegex(ReviewError, "two or three distinct approved backups"):
                load_manifest(root)
            manifest["route_groups"]["complex"] = self.manifest["route_groups"]["complex"]
            manifest["routes"]["qwen4"]["endpoint"] = "private-deployment"
            (root / MANIFEST).write_text(yaml.safe_dump(manifest), encoding="utf-8")
            with self.assertRaisesRegex(ReviewError, "without a deployment endpoint"):
                load_manifest(root)


if __name__ == "__main__":
    unittest.main()
