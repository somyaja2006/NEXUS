import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

with open(BASE / "decision_engine/rules.json") as file:
    rules = json.load(file)

with open(BASE / "activity.json") as file:
    activities = json.load(file)

decisions = []

for activity in activities:
    task = activity["task"]

    if task in rules["allowed_tasks"]:
        result = "In scope"
    elif task in rules["review_tasks"]:
        result = "Needs review"
    else:
        result = "Out of scope"

    decisions.append({
        "agent": activity["agent"],
        "task": task,
        "result": result
    })

    print(activity["agent"], "-", task, "-", result)

with open(BASE / "decisions.json", "w") as file:
    json.dump(decisions, file, indent=4)

print("Decision report saved successfully!")