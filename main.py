import json

from src.agent_graph import build_agent_graph

def main():

    print("\n===== AI PERMISSION DETECTIVE =====")

    # Get user's task
    task = input("\nEnter the task for the AI agent: ").strip()

    if not task:
        print("Error: Task cannot be empty.")
        return

    # Load assigned permissions
    with open("data/agent_permissions.json", "r") as file:
        agent_data = json.load(file)

    print("\nAgent:", agent_data["agent_name"])

    # Prepare initial graph state
    initial_state = {
        "task": task,
        "required_permissions": [],
        "assigned_permissions": agent_data["assigned_permissions"],
        "permission_analysis": [],
        "risk_report": [],
        "attack_paths": [],
        "recommendations": [],
        "audit_result": {}
    }

    # Build LangGraph workflow
    graph = build_agent_graph()

    # Execute the complete workflow
    final_state = graph.invoke(initial_state)

    # Display final results
    print("\n===== FINAL PERMISSION ANALYSIS =====")
    print(json.dumps(final_state["permission_analysis"], indent=4))

    print("\n===== FINAL RISK REPORT =====")
    print(json.dumps(final_state["risk_report"], indent=4))

    print("\n===== POTENTIAL ATTACK PATHS =====")
    print(json.dumps(final_state["attack_paths"], indent=4))

    print("\n===== FINAL RECOMMENDATIONS =====")
    print(json.dumps(final_state["recommendations"], indent=4))

    print("\n===== SECURITY AUDIT REPORT =====")
    print(json.dumps(final_state["audit_result"]["findings"], indent=4))

    print("\n===== FINAL RISK SUMMARY =====")
    print(json.dumps(final_state["audit_result"]["risk_summary"], indent=4))


if __name__ == "__main__":
    main()

