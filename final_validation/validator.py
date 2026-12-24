import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

with open(BASE / "performance_testing/test_report.json", "r") as file:
    report = json.load(file)

print("===== NEXUS FINAL VALIDATION =====")

print("Total Tests:", report["total_tests"])
print("Passed:", report["passed"])
print("Failed:", report["failed"])
print("Performance:", report["overall_result"])

with open(BASE / "decisions.json", "r") as file:
    decisions = json.load(file)

print("\n===== DECISION SUMMARY =====")

for decision in decisions:
    print(
        decision["agent"],
        "-",
        decision["result"]
    )

issues = []

if report["overall_result"] == "FAIL":
    issues.append("Performance limits exceeded")

for decision in decisions:
    if decision["result"] == "Out of scope":
        issues.append("Out-of-scope task detected")

    elif decision["result"] == "Needs review":
        issues.append("Human review required")

if issues:
    final_status = "FAILED"
    reason = "; ".join(issues)
else:
    final_status = "PASSED"
    reason = "All validation checks passed"

print("\n===== FINAL VALIDATION =====")
print("Status:", final_status)
print("Reason:", reason)

final_report = {
    "performance": report,
    "decision_summary": decisions,
    "validation_status": final_status,
    "reason": reason
}

with open(BASE / "final_validation/final_report.json", "w") as file:
    json.dump(final_report, file, indent=4)

print("\nFinal report generated successfully!")