# -*- coding: utf-8 -*-
"""SQAF design-review validation script.
Validates: JSON parsing, reviewer mandatory fields (general-reviewer-validator.json),
skill-quality-report.json structure, assessment-summarizer schema, md template sections.
"""
import json
import os
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = r"C:\Framework-Agnostico-QA\framework-assessment"
SQAF = r"C:\Users\PC 2026\Skill-Quality-Assurance-Framework-SQAF"
SKILLS = ["qa-discovery", "qa-analisis-requerimientos", "qa-planificacion"]
REVIEWERS = {
    "intent-review.json": "Intent Reviewer",
    "instruction-review.json": "Instruction Reviewer",
    "qa-review.json": "QA Reviewer",
}
SEVERITIES = {"INFO", "WARNING", "ERROR", "CRITICAL"}
STATUSES = {"PASS", "PARTIAL", "FAIL"}
RC_KEYS = ["input_tokens", "output_tokens", "total_tokens", "execution_time_seconds"]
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


def cmp_shape(t, o, path):
    if isinstance(t, dict):
        if not isinstance(o, dict):
            bad("%s: not an object" % path)
            return
        for k in t:
            if k not in o:
                bad("%s: missing key '%s'" % (path, k))
            else:
                cmp_shape(t[k], o[k], path + "." + k)
        extra = [k for k in o if k not in t]
        if extra:
            bad("%s: extra keys %s" % (path, extra))
    elif isinstance(t, list):
        if not isinstance(o, list):
            bad("%s: not an array" % path)
    elif t == "int":
        if isinstance(o, bool) or not isinstance(o, int):
            bad("%s: expected int, got %r" % (path, o))
    elif t == "str":
        if not isinstance(o, str):
            bad("%s: expected str, got %r" % (path, o))
    elif t == "float":
        if isinstance(o, bool) or not isinstance(o, (int, float)):
            bad("%s: expected number, got %r" % (path, o))


print("== 1. JSON parse (all assessment artifacts) ==")
json_files = []
for s in SKILLS:
    d = os.path.join(BASE, s + "-assessment")
    for f in sorted(os.listdir(d)):
        if f.endswith(".json"):
            json_files.append(os.path.join(d, f))
for p in json_files:
    try:
        json.load(open(p, encoding="utf-8"))
        ok("parses: " + p.replace(BASE + os.sep, ""))
    except Exception as e:
        bad("parse error %s: %s" % (p, e))

print("== 2. Reviewer artifacts: mandatory fields (general-reviewer-validator.json) ==")
for s in SKILLS:
    d = os.path.join(BASE, s + "-assessment")
    for fname, expected_reviewer in REVIEWERS.items():
        p = os.path.join(d, fname)
        if not os.path.exists(p):
            bad("%s/%s missing" % (s, fname))
            continue
        try:
            a = json.load(open(p, encoding="utf-8"))
        except Exception as e:
            bad("%s: unparseable reviewer artifact: %s" % (s + "/" + fname, e))
            continue
        tag = "%s/%s" % (s, fname)
        if a.get("reviewer") == expected_reviewer:
            ok("%s reviewer='%s'" % (tag, expected_reviewer))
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
        fnd = a.get("findings")
        if isinstance(fnd, list) and fnd:
            fb = []
            for i, f in enumerate(fnd):
                miss = [k for k in ("severity", "category", "message", "evidence", "recommendations")
                        if k not in f]
                if f.get("severity") not in SEVERITIES:
                    miss.append("severity-enum")
                if miss:
                    fb.append("%d:%s" % (i, ",".join(miss)))
            if fb:
                bad("%s findings missing/invalid -> %s" % (tag, "; ".join(fb)))
            else:
                ok("%s findings=%d all with severity/category/message/evidence/recommendations"
                   % (tag, len(fnd)))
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
        ea = a.get("assessment_artifact")
        exp = "framework-assessment/%s-assessment/%s" % (s, fname)
        if ea == exp:
            ok("%s assessment_artifact='%s'" % (tag, ea))
        else:
            bad("%s assessment_artifact=%r expected %r" % (tag, ea, exp))
        if a.get("trace_id") == "trz-20261210-agnostico":
            ok("%s trace_id present" % tag)
        else:
            bad("%s trace_id missing/wrong: %r" % (tag, a.get("trace_id")))

print("== 3. skill-quality-report.json structure vs assets/skill-quality-report.json ==")
tmpl = json.load(open(os.path.join(SQAF, "assets", "skill-quality-report.json"), encoding="utf-8"))
for s in SKILLS:
    p = os.path.join(BASE, s + "-assessment", "skill-quality-report.json")
    if not os.path.exists(p):
        bad("%s report missing" % s)
        continue
    before = len(errors)
    cmp_shape(tmpl, json.load(open(p, encoding="utf-8")), s + "/skill-quality-report.json")
    if len(errors) == before:
        ok("%s: structure matches template (no extra/missing fields)" % s)

print("== 4. Aggregation consistency (reviewer scores -> report) ==")
for s in SKILLS:
    d = os.path.join(BASE, s + "-assessment")
    scores = {}
    for fname in REVIEWERS:
        scores[fname.split("-")[0]] = json.load(open(os.path.join(d, fname), encoding="utf-8"))["score"]
    rep = json.load(open(os.path.join(d, "skill-quality-report.json"), encoding="utf-8"))
    design = round(sum(scores.values()) / 3)
    if rep["assessment_summary"]["design_score"] == design:
        ok("%s design_score=%d matches mean of reviewers %s" % (s, design, scores))
    else:
        bad("%s design_score=%s expected %d" % (s, rep["assessment_summary"]["design_score"], design))
    if rep["assessment_summary"]["overall_score"] == design:
        ok("%s overall_score=%d (execution NOT ASSESSED -> equals design)" % (s, design))
    else:
        bad("%s overall_score mismatch" % s)
    if rep["assessment_summary"]["execution_score"] is None:
        ok("%s execution_score=null (NOT ASSESSED, not invented)" % s)
    else:
        bad("%s execution_score invented: %r" % (s, rep["assessment_summary"]["execution_score"]))
    if rep["reviewer_status"]["eval_review"] == "SKIPPED":
        ok("%s eval_review=SKIPPED" % s)
    else:
        bad("%s eval_review not SKIPPED" % s)
    if not os.path.exists(os.path.join(d, "eval-review.json")):
        ok("%s eval-review.json correctly absent" % s)
    else:
        bad("%s eval-review.json should not exist" % s)

print("== 5. assessment-summarizer.json vs assets/assessment-summarizer-validation-schema.json ==")
ss = json.load(open(os.path.join(SQAF, "assets", "assessment-summarizer-validation-schema.json"),
                    encoding="utf-8"))["mandatory_fields"]
for s in SKILLS:
    p = os.path.join(BASE, s + "-assessment", "assessment-summarizer.json")
    if not os.path.exists(p):
        bad("%s assessment-summarizer.json missing" % s)
        continue
    o = json.load(open(p, encoding="utf-8"))
    before = len(errors)
    cmp_shape(ss, o, s + "/assessment-summarizer.json")
    if len(errors) == before:
        ok("%s: assessment-summarizer.json matches mandatory schema" % s)

print("== 6. skill-quality-report.md sections (assets/skill-quality-report-template.md) ==")
REQUIRED = ["# Skill Quality Assessment Report", "## Assessment Summary", "# Overall Scores",
            "# Skill Classification", "# Reviewer Summary", "# Executive Findings", "## Strengths",
            "## Weaknesses", "## Risks", "# Reviewer Findings", "## Intent Review",
            "## Instruction Review", "## QA Review", "## Eval Results Review", "# Validation Summary",
            "# Resource Consumption", "# Final Recommendation", "# Assessment Artifacts",
            "NOT ASSESSED", "trz-20261210-agnostico"]
for s in SKILLS:
    p = os.path.join(BASE, s + "-assessment", "skill-quality-report.md")
    if not os.path.exists(p):
        bad("%s report.md missing" % s)
        continue
    txt = open(p, encoding="utf-8").read()
    miss = [r for r in REQUIRED if r not in txt]
    if miss:
        bad("%s report.md missing sections: %s" % (s, miss))
    else:
        ok("%s: all %d template sections present + Execution Quality=NOT ASSESSED + trace" % (s, len(REQUIRED)))

print("== 7. Artifact inventory (only expected artifacts per assessment folder) ==")
expected_files = {"intent-review.json", "instruction-review.json", "qa-review.json",
                  "assessment-summarizer.json", "skill-quality-report.json", "skill-quality-report.md"}
for s in SKILLS:
    actual = set(os.listdir(os.path.join(BASE, s + "-assessment")))
    if actual == expected_files:
        ok("%s-assessment: exactly the 6 expected artifacts" % s)
    else:
        bad("%s-assessment unexpected files: %s" % (s, sorted(actual ^ expected_files)))

print("")
print("RESULT: %d checks, %d failures" % (checks, len(errors)))
if errors:
    for e in errors:
        print("  - " + e)
    sys.exit(1)
print("VALIDATION PASSED - all JSON parse, all reviewer artifacts schema-compliant, all reports conform")
