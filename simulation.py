import json
from datetime import datetime

from agents.agent1 import run as agent1
from agents.agent2 import run as agent2
from agents.agent3 import run as agent3
from agents.agent4 import run as agent4

scenario = input("Choose normal or off-mission: ").strip().lower()

if scenario not in ["normal", "off-mission"]:
    print("Invalid scenario.")
    raise SystemExit

with open("mission.json", "r") as file:
    mission = json.load(file)

activities = []

agents = [agent1, agent2, agent3, agent4]

for i, agent in enumerate(agents):
    if i == 2:
        result = agent(scenario)
    else:
        result = agent()

    result["mission_id"] = mission["mission_id"]
    result["event_id"] = i + 1
    result["timestamp"] = datetime.now().isoformat()
    result["scenario"] = scenario

    activities.append(result)
    print(result)

with open("activity.json", "w") as file:
    json.dump(activities, file, indent=4)

print("Activity saved successfully!")