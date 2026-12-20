from typing import TypedDict


class AgentState(TypedDict):

    # User's task
    task: str

    # Permissions identified by Task Understanding Agent
    required_permissions: list[str]

    # Permissions already assigned to the agent
    assigned_permissions: list[str]

    # Permission details retrieved through MCP
    permission_analysis: list[dict]

    # Risk assessment results
    risk_report: list[dict]

    # Potential attack paths identified by NetworkX
    attack_paths: list[dict]

    # Recommendations
    recommendations: list[dict]

    # Final security audit
    audit_result: dict
