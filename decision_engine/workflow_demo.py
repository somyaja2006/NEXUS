print("===== NEXUS WORKFLOW DEMO =====")

task = "Revise design requirements"

print("Current Task:", task)
print("Status: Awaiting Human Review")
print("Workflow Paused")

print("\n1. Approve")
print("2. Reject")

choice = input("Enter your decision: ")

if choice == "1":
    print("Decision: Approved")
    print("Workflow Resumed")
    print("Task Completed")

elif choice == "2":
    print("Decision: Rejected")
    print("Workflow Stopped")
    print("Task Cancelled")

else:
    print("Invalid Choice")
    print("Workflow Remains Paused")