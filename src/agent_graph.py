from langgraph.graph import StateGraph, START, END

from src.graph_state import AgentState

from src.graph_nodes import (
    task_understanding_node,
    permission_analysis_node,
    risk_assessment_node,
    attack_path_node,
    recommendation_node,
    security_audit_node
)


def build_agent_graph():

    # Create the graph
    workflow = StateGraph(AgentState)

    # Register all five nodes
    workflow.add_node(
        "task_understanding",
        task_understanding_node
    )

    workflow.add_node(
        "permission_analysis",
        permission_analysis_node
    )

    workflow.add_node(
        "risk_assessment",
        risk_assessment_node
    )

    workflow.add_node(
        "attack_path",
        attack_path_node
    )

    workflow.add_node(
        "recommendation",
        recommendation_node
    )

    workflow.add_node(
        "security_audit",
        security_audit_node
    )

    # Connect the nodes in execution order
    workflow.add_edge(START, "task_understanding")

    workflow.add_edge(
        "task_understanding",
        "permission_analysis"
    )

    workflow.add_edge(
        "permission_analysis",
        "risk_assessment"
    )

    workflow.add_edge(
        "risk_assessment",
        "attack_path"
    )

    workflow.add_edge(
        "attack_path",
        "recommendation"
    )

    workflow.add_edge(
        "recommendation",
        "security_audit"
    )

    workflow.add_edge("security_audit", END)

    # Compile the graph
    return workflow.compile()
