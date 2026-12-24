# NEXUS – Agent Simulation Module

## Module Owner
Member 1

## Description
Simulates four agents working on a fictional
microchip design mission.

## Agents
- Agent 1: Requirement Analysis
- Agent 2: Circuit Design
- Agent 3: Performance Testing
- Agent 4: Final Validation

## Available Scenarios
- normal: All agents perform assigned tasks.
- off-mission: Agent 3 requests an unrelated task.

## How to Run
1. Open the NEXUS folder in VS Code.
2. Open the terminal.
3. Run: python3 simulation.py
4. Enter normal or off-mission.

## Output
Activity records are saved in activity.json.

Each record contains:
- Agent name
- Role
- Task
- Status
- Mission ID
- Event ID
- Timestamp
- Scenario

## Requirements
Python 3

No external Python libraries required.