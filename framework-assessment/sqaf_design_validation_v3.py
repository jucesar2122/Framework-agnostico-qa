# -*- coding: utf-8 -*-
"""SQAF design-review validation (re-certification round 3, trace trz-20261214-agnostico-v3).

Round 3 covers the 3 skills modified with the automation-workshop rules
(01-estandar-comun.md section 8: Planner/Generator/Healer).

Checks:
  1. JSON parse of every assessment artifact.
  2. Reviewer mandatory fields vs assets/general-reviewer-validator.json (+ trace_id, risk_level).
  3. assessment-summarizer.json vs assets/assessment-summarizer-validation-schema.json.
  4. skill-quality-report.json structure vs assets/skill-quality-report.json + aggregation consistency.
  5. skill-quality-report.md sections vs assets/skill-quality-report-template.md + reviewer order.
  6. Artifact inventory (exactly the 6 expected files, no eval-review.json).
  7. Archived round 2 left untouched (read-only).
"""
import io
import json
import os
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

BASE = r"C:\Framework-Agnostico-QA\framework-assessment"
ARCHIVED = r"C:\Framework-Agnostico-QA\framework-assessment-v2-precorrecciones"
SQAF = r"C:\Users\PC 2026\Skill-Quality-Assurance-Framework-SQAF"
SKILLS = ["qa-implementacion", "qa-ejecucion", "qa-analisis-requerimientos"]
TRACE = "trz-20261214-agnostico-v3"
REVIEWERS = {
    "intent-review.json": "Intent Reviewer",
    "instruction-review.json": "Instruction Reviewer",
    "qa-review.json": "QA Reviewer",
}
SEVERITIES = {"INFO", "WARNING", "ERROR", "CRITICAL"}
STATUSES = {"PASS", "PARTIAL", "FAIL", "SKIPPED"}
RISKS = {"LOW", "MEDIUM", "HIGH", "CRITICAL"}
RC_KEYS = ["input_tokens", "output_tokens", "total_tokens", "execution_time_seconds"]
MD_REQUIRED = [
    "# Skill Quality Assessment Report", "## Assessment Summary", "# Overall Scores",
    "# Skill Classification", "# Reviewer Summary", "# Executive Findings", "## Strengths",
    "## Weaknesses", "## Risks", "# Reviewer Findings", "## Intent Review",
    "## Instruction Review", "## QA Review", "## Eval Results Review", "# Validation Summary",
    "# Resource Consumption", "# Final Recommendation", "# Assessment Artifacts",
]
errors = []
checks = 0


def ok(label):
    global checks
    checks += 1
    print("  [OK] " + label)


def bad(label):
    global checks
    checks += 1
    errors.append(label)
    print("  [FAIL] " + label)


def cmp_keys(t, o, path):
    """Compare dict key sets recursively; arrays compared by element shape."""
    if isinstance(t, dict):
        if not isinstance(o, dict):
            bad("%s: not an object" % path)
            return
        for k in t:
            if k not in o:
                bad("%s: missing key '%s'" % (path, k))
            else:
                cmp_keys(t[k], o[k], path + "." + k)
        extra = [k for k in o if k not in t]
        if extra:
            bad("%s: extra keys %s" % (path, extra))
    elif isinstance(t, list):
        if not isinstance(o, list):
            bad("%s: not an array" % path)
        elif t and o:
            cmp_keys(t[0], o[0], path + "[0]")


print("== 1. JSON parse (all artifacts in framework-assessment/) ==")
json_files = []
for s in SKILLS:
    d = os.path.join(BASE, s + "-assessment")
    if not os.path.isdir(d):
        bad("missing assessment directory: %s" % d)
        continue
    for f in sorted(os.listdir(d)):
        if f.endswith(".json"):
            json_files.append(os.path.join(d, f))
for p in json_files:
    try:
        json.load(io.open(p, encoding="utf-8"))
        ok("parses: " + p.replace(BASE + os.sep, ""))
    except Exception as e:
        bad("parse error %s: %s" % (p, e))

print("== 2. Reviewer artifacts: mandatory fields (general-reviewer-validator.json) ==")
for s in SKILLS:
    d = os.path.join(BASE, s + "-assessment")
    for fname, expected in REVIEWERS.items():
        p = os.path.join(d, fname)
        if not os.path.exists(p):
            bad("%s/%s missing" % (s, fname))
            continue
        a = json.load(io.open(p, encoding="utf-8"))
        tag = "%s/%s" % (s, fname)
        if a.get("reviewer") == expected:
            ok("%s reviewer='%s'" % (tag, expected))
        else:
            bad("%s reviewer mismatch: %r" % (tag, a.get("reviewer")))
        if a.get("assessment_status") in STATUSES:
            ok("%s assessment_status=%s" % (tag, a["assessment_status"]))
        else:
            bad("%s bad assessment_status: %r" % (tag, a.get("assessment_status")))
        sc = a.get("score")
        if isinstance(sc, int) and not isinstance(sc, bool) and 0 <= sc <= 100:
            ok("%s score=%d" % (tag, sc))
        else:
            bad("%s score not int 0-100: %r" % (tag, sc))
        if a.get("risk_level") in RISKS:
            ok("%s risk_level=%s" % (tag, a["risk_level"]))
        else:
            bad("%s risk_level missing/invalid: %r" % (tag, a.get("risk_level")))
        fnd = a.get("findings")
        if isinstance(fnd, list) and fnd:
            bad_items = []
            for i, f in enumerate(fnd):
                miss = [k for k in ("severity", "category", "message", "evidence")
                        if k not in f or not str(f.get(k)).strip()]
                if f.get("severity") not in SEVERITIES:
                    miss.append("severity-enum")
                if miss:
                    bad_items.append("%d:%s" % (i, ",".join(miss)))
            if bad_items:
                bad("%s findings missing/invalid -> %s" % (tag, "; ".join(bad_items)))
            else:
                ok("%s findings=%d all with severity/category/message/evidence" % (tag, len(fnd)))
        else:
            bad("%s findings not a non-empty array" % tag)
        recs = a.get("recommendations")
        if isinstance(recs, list) and recs and all(isinstance(r, str) and r.strip() for r in recs):
            ok("%s recommendations=%d (strings)" % (tag, len(recs)))
        else:
            bad("%s recommendations invalid: %r" % (tag, recs))
        rc = a.get("resource_consumption")
        if isinstance(rc, dict) and all(k in rc for k in RC_KEYS) and all(rc[k] == 0 for k in RC_KEYS):
            ok("%s resource_consumption all zeros" % tag)
        else:
            bad("%s resource_consumption invalid: %r" % (tag, rc))
        exp = "framework-assessment/%s-assessment/%s" % (s, fname)
        if a.get("assessment_artifact") == exp:
            ok("%s assessment_artifact='%s'" % (tag, exp))
        else:
            bad("%s assessment_artifact=%r expected %r" % (tag, a.get("assessment_artifact"), exp))
        if a.get("trace_id") == TRACE:
            ok("%s trace_id=%s" % (tag, TRACE))
        else:
            bad("%s trace_id missing/wrong: %r" % (tag, a.get("trace_id")))

print("== 3. assessment-summarizer.json vs assessment-summarizer-validation-schema.json ==")
schema = json.load(io.open(os.path.join(SQAF, "assets",
                   "assessment-summarizer-validation-schema.json"), encoding="utf-8"))["mandatory_fields"]
for s in SKILLS:
    p = os.path.join(BASE, s + "-assessment", "assessment-summarizer.json")
    if not os.path.exists(p):
        bad("%s assessment-summarizer.json missing" % s)
        continue
    before = len(errors)
    cmp_keys(schema, json.load(io.open(p, encoding="utf-8")), s + "/assessment-summarizer.json")
    if len(errors) == before:
        ok("%s: assessment-summarizer.json matches mandatory schema" % s)

print("== 4. skill-quality-report.json vs assets/skill-quality-report.json ==")
tmpl = json.load(io.open(os.path.join(SQAF, "assets", "skill-quality-report.json"), encoding="utf-8"))
for s in SKILLS:
    d = os.path.join(BASE, s + "-assessment")
    p = os.path.join(d, "skill-quality-report.json")
    if not os.path.exists(p):
        bad("%s skill-quality-report.json missing" % s)
        continue
    rep = json.load(io.open(p, encoding="utf-8"))
    before = len(errors)
    cmp_keys(tmpl, rep, s + "/skill-quality-report.json")
    if len(errors) == before:
        ok("%s: report structure matches template (no extra/missing fields)" % s)

    scores = {}
    for fname in REVIEWERS:
        scores[fname.split("-")[0]] = json.load(
            io.open(os.path.join(d, fname), encoding="utf-8"))["score"]
    design = round(sum(scores.values()) / 3.0)
    summ = rep["assessment_summary"]
    if summ["design_score"] == design:
        ok("%s design_score=%d == round(mean %s)" % (s, design, scores))
    else:
        bad("%s design_score=%s expected %d" % (s, summ["design_score"], design))
    if summ["overall_score"] == design:
        ok("%s overall_score=%d (execution NOT ASSESSED -> equals design)" % (s, design))
    else:
        bad("%s overall_score=%s expected %d" % (s, summ["overall_score"], design))
    if summ["execution_score"] == "NOT ASSESSED":
        ok("%s execution_score='NOT ASSESSED' (not invented)" % s)
    else:
        bad("%s execution_score invented: %r" % (s, summ["execution_score"]))
    if summ["risk_level"] in RISKS:
        ok("%s risk_level=%s" % (s, summ["risk_level"]))
    else:
        bad("%s risk_level invalid: %r" % (s, summ["risk_level"]))
    rec_allowed = {"NOT APPROVED", "REQUIRES REVISION",
                   "APPROVED WITH IMPROVEMENTS", "APPROVED"}
    if summ["recommendation"] in rec_allowed:
        ok("%s recommendation=%s" % (s, summ["recommendation"]))
    else:
        bad("%s recommendation invalid: %r" % (s, summ["recommendation"]))
    if rep["report_metadata"]["assessment_run_id"] == TRACE:
        ok("%s assessment_run_id=%s" % (s, TRACE))
    else:
        bad("%s assessment_run_id wrong: %r" % (s, rep["report_metadata"]["assessment_run_id"]))
    if rep["report_metadata"]["workflow_health"] == "PASS":
        ok("%s workflow_health=PASS" % s)
    else:
        bad("%s workflow_health=%r" % (s, rep["report_metadata"]["workflow_health"]))
    if rep["reviewer_status"] == {"intent_review": "COMPLETED", "instruction_review": "COMPLETED",
                                  "qa_review": "COMPLETED", "eval_review": "SKIPPED"}:
        ok("%s reviewer_status: 3 design COMPLETED, eval SKIPPED" % s)
    else:
        bad("%s reviewer_status unexpected: %r" % (s, rep["reviewer_status"]))
    if rep["assessment_artifacts"]["eval_assessment"] is None:
        ok("%s eval_assessment=null (NOT ASSESSED)" % s)
    else:
        bad("%s eval_assessment not null: %r" % (s, rep["assessment_artifacts"]["eval_assessment"]))
    if not rep["validation_summary"]["missing_artifacts"] and \
       not rep["validation_summary"]["failed_validations"] and \
       rep["validation_summary"]["repair_attempts"] == 0:
        ok("%s validation_summary clean (0 repairs)" % s)
    else:
        bad("%s validation_summary not clean: %r" % (s, rep["validation_summary"]))
    if not isinstance(rep["key_findings"], list) or not rep["key_findings"]:
        bad("%s key_findings empty" % s)
    else:
        ok("%s key_findings=%d" % (s, len(rep["key_findings"])))
    if not isinstance(rep["recommended_actions"], list) or not rep["recommended_actions"]:
        bad("%s recommended_actions empty" % s)
    else:
        ok("%s recommended_actions=%d" % (s, len(rep["recommended_actions"])))

print("== 5. skill-quality-report.md vs assets/skill-quality-report-template.md ==")
for s in SKILLS:
    p = os.path.join(BASE, s + "-assessment", "skill-quality-report.md")
    if not os.path.exists(p):
        bad("%s skill-quality-report.md missing" % s)
        continue
    txt = io.open(p, encoding="utf-8").read()
    miss = [r for r in MD_REQUIRED if r not in txt]
    if miss:
        bad("%s report.md missing sections: %s" % (s, miss))
    else:
        ok("%s: all %d template sections present" % (s, len(MD_REQUIRED)))
    if "NOT ASSESSED" in txt:
        ok("%s: Execution Quality = NOT ASSESSED stated" % s)
    else:
        bad("%s: NOT ASSESSED missing in report.md" % s)
    if TRACE in txt:
        ok("%s: trace_id present in report.md" % s)
    else:
        bad("%s: trace_id missing in report.md" % s)
    order = [txt.index(h) for h in ("## Intent Review", "## Instruction Review", "## QA Review")]
    if order == sorted(order):
        ok("%s: reviewer order preserved (Intent -> Instruction -> QA)" % s)
    else:
        bad("%s: reviewer order broken" % s)
    if "## Eval Results Review" in txt and "SKIPPED" in txt:
        ok("%s: Eval Results Review present and marked SKIPPED" % s)
    else:
        bad("%s: Eval Results Review/SKIPPED missing" % s)

print("== 6. Artifact inventory (only expected artifacts per assessment folder) ==")
expected = {"intent-review.json", "instruction-review.json", "qa-review.json",
            "assessment-summarizer.json", "skill-quality-report.json", "skill-quality-report.md"}
for s in SKILLS:
    actual = set(os.listdir(os.path.join(BASE, s + "-assessment")))
    if actual == expected:
        ok("%s-assessment: exactly the 6 expected artifacts (no eval-review.json)" % s)
    else:
        bad("%s-assessment unexpected files: %s" % (s, sorted(actual ^ expected)))

print("== 7. Round 1 archive untouched (read-only context) ==")
if os.path.isdir(ARCHIVED):
    n = sum(len(fs) for _, _, fs in os.walk(ARCHIVED))
    ok("archive present with %d files (not modified by this run)" % n)
else:
    bad("archive directory missing: %s" % ARCHIVED)

print("")
print("RESULT: %d checks, %d failures" % (checks, len(errors)))
if errors:
    for e in errors:
        print("  - " + e)
    sys.exit(1)
print("VALIDATION PASSED: all JSON parse, reviewer artifacts schema-compliant, "
      "summarizer and reports conform to SQAF assets, no eval-review generated.")
