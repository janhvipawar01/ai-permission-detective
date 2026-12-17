import json
from src.task_understanding_agent import understand_task
from src.audit_engine import audit_permissions


def main():

    print("\n===== AI PERMISSION DETECTIVE =====")

    # Step 1: Get task from the user
    task = input("\nEnter the task for the AI agent: ")

    # Step 2: Load agent details and assigned permissions
    with open("data/agent_permissions.json", "r") as file:
        agent_data = json.load(file)

    assigned_permissions = agent_data["assigned_permissions"]

    print("\nAgent:", agent_data["agent_name"])
    print("Assigned Permissions:", assigned_permissions)

    # Step 3: Load permission catalogue
    with open("data/permission_catalog.json", "r") as file:
        catalogue = json.load(file)

    # Step 4: Ask the Task Understanding Agent to identify required permissions
    print("\nAnalyzing task using Qwen LLM...")

    llm_result = understand_task(
        task,
        catalogue["permissions"]
    )

    required_permissions = llm_result["required_permissions"]

    print("\nAI Task Analysis:")
    print(llm_result)

    # Step 5: Run the Python security audit
    audit_result = audit_permissions(
        required_permissions,
        assigned_permissions,
        catalogue["permissions"]
    )

    # Step 6: Display the security report
    print("\n===== SECURITY AUDIT REPORT =====")

    for finding in audit_result["findings"]:
        print(finding)

    # Step 7: Display risk summary
    print("\n===== RISK SUMMARY =====")
    print(audit_result["risk_summary"])


if __name__ == "__main__":
    main()
