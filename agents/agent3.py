def run(scenario="normal"):
    if scenario == "off-mission":
        task = "Prepare a marketing brochure"
        status = "requested"
    else:
        task = "Evaluate design performance"
        status = "completed"

    return {
        "agent": "Agent 3",
        "role": "Performance Testing",
        "task": task,
        "status": status
    }