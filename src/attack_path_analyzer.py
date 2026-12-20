import networkx as nx


def analyze_attack_paths(permission_analysis):

    # Create a directed graph
    graph = nx.DiGraph()

    # Collect assigned permission IDs
    assigned_permissions = {
        permission["permission_id"]
        for permission in permission_analysis
    }

    attack_paths = []

    # Define potential customer data exposure path
    if {
        "read_customer_data",
        "send_external_email"
    }.issubset(assigned_permissions):

        graph.add_edges_from([
            ("AI Agent", "read_customer_data"),
            ("read_customer_data", "Customer Data Access"),
            ("Customer Data Access", "send_external_email"),
            ("send_external_email", "External Data Exposure")
        ])

        path = nx.shortest_path(
            graph,
            source="AI Agent",
            target="External Data Exposure"
        )

        attack_paths.append({
            "path_type": "Customer Data Exposure",
            "risk_level": "Critical",
            "path": path,
            "description": (
                "The agent has the potential to access "
                "customer data and send information externally."
            )
        })

    # Define potential document exposure path
    if {
        "read_documents",
        "share_documents"
    }.issubset(assigned_permissions):

        graph.add_edges_from([
            ("AI Agent", "read_documents"),
            ("read_documents", "Document Access"),
            ("Document Access", "share_documents"),
            ("share_documents", "External Document Sharing")
        ])

        path = nx.shortest_path(
            graph,
            source="AI Agent",
            target="External Document Sharing"
        )

        attack_paths.append({
            "path_type": "Document Exposure",
            "risk_level": "High",
            "path": path,
            "description": (
                "The agent has the potential to read "
                "documents and share them externally."
            )
        })

    return attack_paths
