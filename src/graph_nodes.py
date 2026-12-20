from src.task_understanding_agent import understand_task
from src.permission_analysis_agent import analyze_permissions
from src.risk_assessment_agent import assess_risks
from src.recommendation_agent import generate_recommendations
from src.audit_engine import audit_permissions
from src.attack_path_analyzer import analyze_attack_paths


def task_understanding_node(state):

    print("\n===== TASK UNDERSTANDING NODE =====")

    task = state["task"]

    # Load permission catalogue
    import json

    with open("data/permission_catalog.json", "r") as file:
        catalogue = json.load(file)

    permission_catalogue = catalogue["permissions"]

    # Run Task Understanding Agent
    result = understand_task(
        task,
        permission_catalogue
    )

    # Return updated state
    return {
        "required_permissions": result["required_permissions"]
    }


def permission_analysis_node(state):

    print("\n===== PERMISSION ANALYSIS NODE =====")

    # Load permission catalogue
    import json

    with open("data/permission_catalog.json", "r") as file:
        catalogue = json.load(file)

    permission_catalogue = catalogue["permissions"]

    # Get required and assigned permissions
    required_permissions = state["required_permissions"]
    assigned_permissions = state["assigned_permissions"]

    # Run MCP-based Permission Analysis Agent
    result = analyze_permissions(
        required_permissions,
        assigned_permissions,
        permission_catalogue
    )

    # Return updated state
    return {
        "permission_analysis": result
    }


def risk_assessment_node(state):

    print("\n===== RISK ASSESSMENT NODE =====")

    # Get permission analysis results
    permission_analysis = state["permission_analysis"]

    # Run Risk Assessment Agent
    result = assess_risks(permission_analysis)

    # Return updated state
    return {
        "risk_report": result
    }



def recommendation_node(state):

    print("\n===== RECOMMENDATION NODE =====")

    # Get previous agent results
    permission_analysis = state["permission_analysis"]
    risk_report = state["risk_report"]

    # Generate recommendations
    result = generate_recommendations(
        permission_analysis,
        risk_report
    )

    # Return updated state
    return {
        "recommendations": result
    }


def security_audit_node(state):

    print("\n===== SECURITY AUDIT NODE =====")

    # Load permission catalogue
    import json

    with open("data/permission_catalog.json", "r") as file:
        catalogue = json.load(file)

    permission_catalogue = catalogue["permissions"]

    # Run security audit
    result = audit_permissions(
        state["required_permissions"],
        state["assigned_permissions"],
        permission_catalogue
    )

    return {
        "audit_result": result
    }


def attack_path_node(state):

    print("\n===== ATTACK-PATH ANALYSIS NODE =====")

    # Get permission analysis results
    permission_analysis = state["permission_analysis"]

    # Analyze potential attack paths using NetworkX
    result = analyze_attack_paths(permission_analysis)

    print("Potential Attack Paths:", result)

    # Return updated state
    return {
        "attack_paths": result
    }

