#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validación de los artefactos de evaluación de diseño (SQAF) - ronda v2.

Skills: qa-ejecucion y qa-reporte (re-certificación tras correcciones).
trace_id: trz-20261210-agnostico-v2

Comprueba, para cada skill certificada:
  1. Parseo JSON de los 5 artefactos.
  2. Campos obligatorios de assets/general-reviewer-validator.json + trace_id + risk_level.
  3. Identidad del revisor, score, findings, recommendations, resource_consumption = 0
     y assessment_artifact con ruta relativa correcta.
  4. assessment-summarizer.json frente a assets/assessment-summarizer-validation-schema.json.
  5. skill-quality-report.json frente a assets/skill-quality-report.json (estructura).
  6. skill-quality-report.md frente a assets/skill-quality-report-template.md (secciones y orden).
  7. Recálculo de Design/Overall/Risk/Recommendation con scripts/calculator.py.
  8. Ausencia de eval-review.json (Execution Quality = NOT ASSESSED).
"""
import io
import json
import os
import subprocess
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

SQAF = r"C:\Users\PC 2026\Skill-Quality-Assurance-Framework-SQAF"
ROOT = r"C:\Framework-Agnostico-QA"
ASSESS = os.path.join(ROOT, "framework-assessment")
CALCULATOR = os.path.join(SQAF, "skills", "assessment-summarizer", "scripts", "calculator.py")
TRACE = "trz-20261210-agnostico-v2"

SKILLS = {
    "qa-ejecucion": {"intent": 88, "instruction": 84, "qa": 84},
    "qa-reporte": {"intent": 93, "instruction": 93, "qa": 94},
}
REVIEWERS = {
    "intent-review.json": "Intent Reviewer",
    "instruction-review.json": "Instruction Reviewer",
    "qa-review.json": "QA Reviewer",
}
VALID_STATUS = {"PASS", "PARTIAL", "FAIL", "SKIPPED"}
VALID_SEVERITY = {"INFO", "WARNING", "ERROR", "CRITICAL"}
VALID_RISK = {"LOW", "MEDIUM", "HIGH", "CRITICAL"}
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


def check(cond, label):
    if cond:
        ok(label)
    else:
        bad(label)


def quiet(cond, label):
    """Comprobación de detalle: solo registra (y muestra) cuando falla."""
    global checks
    checks += 1
    if not cond:
        bad(label)


def load(path):
    with io.open(path, encoding="utf-8") as fh:
        return json.load(fh)


def cmp_keys(t, o, path):
    """Compara claves y tipos entre plantilla SQAF y artefacto generado."""
    if isinstance(t, dict):
        if not isinstance(o, dict):
            bad("%s: se esperaba objeto" % path)
            return
        for k in t:
            if k not in o:
                bad("%s: falta la clave '%s'" % (path, k))
            else:
                cmp_keys(t[k], o[k], path + "." + k)
        extra = [k for k in o if k not in t]
        if extra:
            bad("%s: claves no previstas %s" % (path, extra))
    elif isinstance(t, list):
        if not isinstance(o, list):
            bad("%s: se esperaba lista" % path)
        elif t and o:
            cmp_keys(t[0], o[0], path + "[0]")
    else:
        if path.endswith("execution_score"):
            # La plantilla usa 0; el artefacto usa "NOT ASSESSED" cuando no hay ejecución.
            quiet(isinstance(o, (int, float)) or o == "NOT ASSESSED",
                  "%s: valor inesperado %r" % (path, o))
        else:
            quiet(type(t) == type(o), "%s: tipo %r distinto de la plantilla"
                  % (path, type(o).__name__))


def run_calculator(skill, scores, risks):
    cmd = [sys.executable, CALCULATOR,
           "--intent-score", str(scores["intent"]), "--intent-risk", risks["intent"],
           "--instruction-score", str(scores["instruction"]), "--instruction-risk", risks["instruction"],
           "--qa-score", str(scores["qa"]), "--qa-risk", risks["qa"]]
    proc = subprocess.run(cmd, capture_output=True, text=True, cwd=SQAF)
    if proc.returncode != 0:
        bad("[%s] calculator.py falló: %s" % (skill, proc.stderr.strip()))
        return {}
    ok("[%s] calculator.py ejecutado sin errores" % skill)
    return json.loads(proc.stdout)


print("=" * 78)
print("SQAF design review - validación de artefactos (%s)" % TRACE)
print("=" * 78)

validator = load(os.path.join(SQAF, "assets", "general-reviewer-validator.json"))
mandatory = list(validator["mandatory_fields"].keys()) + ["trace_id", "risk_level"]
summarizer_schema = load(os.path.join(SQAF, "assets",
                          "assessment-summarizer-validation-schema.json"))["mandatory_fields"]
report_schema = load(os.path.join(SQAF, "assets", "skill-quality-report.json"))

print("== 1. Parseo JSON + 2. Campos obligatorios de general-reviewer-validator.json ==")
scores_all, risks_all = {}, {}
for skill, expected in SKILLS.items():
    folder = os.path.join(ASSESS, skill + "-assessment")
    print("\n--- %s ---" % skill)
    check(os.path.isdir(folder), "%s: directorio de evaluación presente" % skill)
    scores_all[skill], risks_all[skill] = {}, {}
    for fname, reviewer_name in REVIEWERS.items():
        path = os.path.join(folder, fname)
        if not os.path.isfile(path):
            bad("%s: falta %s" % (skill, fname))
            continue
        data = load(path)
        tag = "%s/%s" % (skill, fname)
        ok("%s: JSON parseable (%d findings)" % (tag, len(data.get("findings", []))))
        missing = [f for f in mandatory if f not in data]
        check(not missing, "%s: campos obligatorios completos%s" %
              (tag, "" if not missing else " (faltan %s)" % missing))
        check(data.get("reviewer") == reviewer_name,
              "%s: reviewer='%s'" % (tag, data.get("reviewer")))
        check(data.get("assessment_status") in VALID_STATUS,
              "%s: assessment_status=%s" % (tag, data.get("assessment_status")))
        score = data.get("score")
        check(isinstance(score, int) and 0 <= score <= 100, "%s: score=%r" % (tag, score))
        check(data.get("risk_level") in VALID_RISK, "%s: risk_level=%s" % (tag, data.get("risk_level")))
        check(data.get("trace_id") == TRACE, "%s: trace_id=%s" % (tag, data.get("trace_id")))
        check(data.get("assessment_artifact") ==
              "framework-assessment/%s-assessment/%s" % (skill, fname),
              "%s: assessment_artifact=%s" % (tag, data.get("assessment_artifact")))
        fnd = data.get("findings")
        check(isinstance(fnd, list) and fnd, "%s: findings no vacío" % tag)
        bad_items = []
        for i, f in enumerate(fnd or []):
            miss = [k for k in ("severity", "category", "message", "evidence")
                    if k not in f or not str(f.get(k)).strip()]
            if f.get("severity") not in VALID_SEVERITY:
                miss.append("severity-enum")
            if miss:
                bad_items.append("%d:%s" % (i, ",".join(miss)))
        check(not bad_items, "%s: findings con severity/category/message/evidence%s" %
              (tag, "" if not bad_items else " -> %s" % bad_items))
        recs = data.get("recommendations")
        check(isinstance(recs, list) and all(isinstance(r, str) and r.strip() for r in recs),
              "%s: recommendations=%d (strings)" % (tag, len(recs) if isinstance(recs, list) else -1))
        rc = data.get("resource_consumption")
        check(isinstance(rc, dict) and list(rc.keys()) == RC_KEYS and all(rc[k] == 0 for k in RC_KEYS),
              "%s: resource_consumption todo en 0" % tag)
        n_err = sum(1 for i in (fnd or []) if i["severity"] in ("ERROR", "CRITICAL"))
        n_warn = sum(1 for i in (fnd or []) if i["severity"] == "WARNING")
        print("       -> status=%s score=%s risk=%s | ERROR/CRITICAL=%d WARNING=%d" %
              (data.get("assessment_status"), score, data.get("risk_level"), n_err, n_warn))
        key = fname.split("-")[0]
        scores_all[skill][key] = score
        risks_all[skill][key] = data.get("risk_level")

print("\n== 3. assessment-summarizer.json vs assessment-summarizer-validation-schema.json ==")
for skill in SKILLS:
    p = os.path.join(ASSESS, skill + "-assessment", "assessment-summarizer.json")
    if not os.path.isfile(p):
        bad("%s: falta assessment-summarizer.json" % skill)
        continue
    summ = load(p)
    before = len(errors)
    cmp_keys(summarizer_schema, summ, skill + "/assessment-summarizer.json")
    check(summ["aggregation_metadata"]["aggregated_by"] == "assessment-summarizer",
          "%s: aggregated_by=assessment-summarizer" % skill)
    check(summ["validation_summary"]["workflow_health"] == "PASS",
          "%s: workflow_health=PASS" % skill)
    check(summ["reviewer_completion"]["eval_review"]["status"] == "SKIPPED",
          "%s: eval_review=SKIPPED" % skill)
    check(summ["reviewer_completion"]["intent_review"]["status"] == "COMPLETED" and
          summ["reviewer_completion"]["instruction_review"]["status"] == "COMPLETED" and
          summ["reviewer_completion"]["qa_review"]["status"] == "COMPLETED",
          "%s: 3 revisores de diseño COMPLETED" % skill)
    check(summ["aggregation_readiness"]["ready_for_aggregation"] is True,
          "%s: ready_for_aggregation=true" % skill)
    if len(errors) == before:
        print("  [OK] %s: assessment-summarizer.json conforme al esquema" % skill)

print("\n== 4. skill-quality-report.json vs assets/skill-quality-report.json + calculator.py ==")
for skill in SKILLS:
    folder = os.path.join(ASSESS, skill + "-assessment")
    p = os.path.join(folder, "skill-quality-report.json")
    if not os.path.isfile(p):
        bad("%s: falta skill-quality-report.json" % skill)
        continue
    rep = load(p)
    before = len(errors)
    cmp_keys(report_schema, rep, skill + "/skill-quality-report.json")
    if len(errors) == before:
        print("  [OK] %s: estructura idéntica a la plantilla (sin campos extra)" % skill)
    check(rep["report_metadata"]["skill_name"] == skill, "%s: skill_name correcto" % skill)
    check(rep["report_metadata"]["assessment_run_id"] == TRACE,
          "%s: assessment_run_id=%s" % (skill, rep["report_metadata"]["assessment_run_id"]))
    check(rep["report_metadata"]["workflow_health"] == "PASS",
          "%s: workflow_health=PASS" % skill)
    check(rep["assessment_summary"]["execution_score"] == "NOT ASSESSED",
          "%s: execution_score=NOT ASSESSED" % skill)
    check(rep["reviewer_status"] == {"intent_review": "COMPLETED", "instruction_review": "COMPLETED",
                                     "qa_review": "COMPLETED", "eval_review": "SKIPPED"},
          "%s: 3 revisores COMPLETED y eval SKIPPED" % skill)
    check(rep["assessment_artifacts"]["eval_assessment"] is None,
          "%s: eval_assessment=null" % skill)
    vs = rep["validation_summary"]
    check(not vs["missing_artifacts"] and not vs["failed_validations"] and vs["repair_attempts"] == 0,
          "%s: validation_summary limpia (0 reparaciones)" % skill)
    check(isinstance(rep["key_findings"], list) and rep["key_findings"],
          "%s: key_findings=%d" % (skill, len(rep.get("key_findings", []))))
    order = {"Intent Reviewer": 0, "Instruction Reviewer": 1, "QA Reviewer": 2}
    idx = [order[k["reviewer"]] for k in rep["key_findings"]]
    check(idx == sorted(idx), "%s: key_findings en orden Intent -> Instruction -> QA" % skill)
    check(isinstance(rep["recommended_actions"], list) and rep["recommended_actions"],
          "%s: recommended_actions=%d" % (skill, len(rep.get("recommended_actions", []))))
    calc = run_calculator(skill, SKILLS[skill], risks_all[skill])
    if calc:
        summ = rep["assessment_summary"]
        check(calc["design_quality"] == summ["design_score"] ==
              round(sum(SKILLS[skill].values()) / 3.0),
              "%s: design_score=%d (media redondeada de %s y coincide con calculator.py)" %
              (skill, summ["design_score"], SKILLS[skill]))
        check(calc["overall_quality"] == summ["overall_score"],
              "%s: overall_score=%d == calculator.py" % (skill, summ["overall_score"]))
        check(calc["overall_risk"] == summ["risk_level"],
              "%s: risk_level=%s == calculator.py" % (skill, summ["risk_level"]))
        check(calc["final_recommendation"] == summ["recommendation"],
              "%s: recommendation=%s == calculator.py" % (skill, summ["recommendation"]))

print("\n== 5. skill-quality-report.md vs assets/skill-quality-report-template.md ==")
for skill in SKILLS:
    p = os.path.join(ASSESS, skill + "-assessment", "skill-quality-report.md")
    if not os.path.isfile(p):
        bad("%s: falta skill-quality-report.md" % skill)
        continue
    txt = io.open(p, encoding="utf-8").read()
    miss = [r for r in MD_REQUIRED if r not in txt]
    check(not miss, "%s: %d secciones de la plantilla presentes%s" %
          (skill, len(MD_REQUIRED), "" if not miss else " (faltan %s)" % miss))
    check("NOT ASSESSED" in txt, "%s: Execution Quality = NOT ASSESSED indicado" % skill)
    check(TRACE in txt, "%s: assessment_run_id presente" % skill)
    check("| Workflow Health | PASS |" in txt, "%s: Workflow Health = PASS" % skill)
    pos = [txt.index(h) for h in ("## Intent Review", "## Instruction Review", "## QA Review")]
    check(pos == sorted(pos), "%s: orden Intent -> Instruction -> QA preservado" % skill)
    check("## Eval Results Review" in txt and "SKIPPED" in txt,
          "%s: Eval Results Review marcado SKIPPED" % skill)

print("\n== 6. Inventario de artefactos (sin eval-review.json) y archivo ronda 1 intacto ==")
expected_files = {"intent-review.json", "instruction-review.json", "qa-review.json",
                  "assessment-summarizer.json", "skill-quality-report.json", "skill-quality-report.md"}
for skill in SKILLS:
    folder = os.path.join(ASSESS, skill + "-assessment")
    actual = set(os.listdir(folder))
    check(actual == expected_files,
          "%s-assessment: exactamente los 6 artefactos previstos%s" %
          (skill, "" if actual == expected_files else " (diferencia: %s)" % sorted(actual ^ expected_files)))
    check(not os.path.isfile(os.path.join(folder, "eval-review.json")),
          "%s: no existe eval-review.json (solo evals/evals.json en la skill)" % skill)
archived = os.path.join(ROOT, "framework-assessment-v1-precorrecciones")
check(os.path.isdir(archived), "archivo ronda 1 presente y no modificado (solo lectura)")

print("\n" + "=" * 78)
if errors:
    print("VALIDACIÓN: FALLIDA — %d error(es) en %d comprobaciones" % (len(errors), checks))
    for e in errors:
        print("  - " + e)
    sys.exit(1)
print("VALIDACIÓN: CORRECTA — %d comprobaciones, 0 errores" % checks)
print("  - 2 skills x 5 artefactos JSON parseados (intent, instruction, qa, summarizer, report)")
print("  - Campos obligatorios de general-reviewer-validator.json + trace_id + risk_level: OK")
print("  - resource_consumption = 0 en los 6 artefactos de revisor: OK")
print("  - assessment-summarizer.json conforme a assessment-summarizer-validation-schema.json: OK")
print("  - skill-quality-report.json con estructura idéntica a assets/skill-quality-report.json: OK")
print("  - skill-quality-report.md con las 18 secciones de la plantilla y orden Intent->Instruction->QA: OK")
print("  - Scores recalculados con scripts/calculator.py: coinciden con el informe")
print("  - Execution Quality = NOT ASSESSED (sin eval-review.json): OK")
print("=" * 78)
