import json
from pathlib import Path

BASE = Path(__file__).resolve().parent

with open(BASE / "test_cases.json", "r") as file:
    tests = json.load(file)

results = []

print("===== NEXUS PERFORMANCE TESTING =====")

for test in tests:
    name = test["test"]
    value = test["value"]
    limit = test["limit"]

    if value <= limit:
        status = "PASS"
    else:
        status = "FAIL"

    results.append({
        "test": name,
        "value": value,
        "limit": limit,
        "status": status
    })

    print(name, "-", status)

passed = 0
failed = 0

for result in results:
    if result["status"] == "PASS":
        passed += 1
    else:
        failed += 1

overall = "PASS" if failed == 0 else "FAIL"

print("\n===== PERFORMANCE SUMMARY =====")
print("Total Tests:", len(results))
print("Passed:", passed)
print("Failed:", failed)
print("Overall Result:", overall)

report = {
    "total_tests": len(results),
    "passed": passed,
    "failed": failed,
    "overall_result": overall,
    "test_results": results
}

with open(BASE / "test_report.json", "w") as file:
    json.dump(report, file, indent=4)

print("Performance report generated!")