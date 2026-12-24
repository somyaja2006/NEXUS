
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent

scripts = [
    "simulation.py",
    "decision_engine/evaluator.py",
    "performance_testing/performance.py",
    "final_validation/validator.py"
]

print("===== NEXUS FULL DEMO =====", flush=True)

for script in scripts:
    print(f"\n>>> Running {script}", flush=True)

    subprocess.run(
        [sys.executable, str(BASE / script)],
        cwd=BASE,
        check=True
    )

print("\n===== NEXUS DEMO COMPLETED =====")
print("Final report: final_validation/final_report.json")
