def assess_risks(permission_analysis):

    risk_report = []

    # Identify individual permission risks
    for permission in permission_analysis:

        if not permission["required"]:

            risk_report.append({
                "permission_id": permission["permission_id"],
                "risk_level": permission["risk"].capitalize(),
                "destructive": permission["destructive"],
                "sensitive": permission["sensitive"],
                "reason": (
                    "Allows destructive actions"
                    if permission["destructive"]
                    else "Involves sensitive data"
                    if permission["sensitive"]
                    else "Provides unnecessary access"
                )
            })

    # Identify combinations of assigned permissions
    assigned_permissions = {
        permission["permission_id"]
        for permission in permission_analysis
    }

    # Rule 1: Document exposure
    if {
        "read_documents",
        "share_documents"
    }.issubset(assigned_permissions):

        risk_report.append({
            "permission_id": "combination_document_exposure",
            "risk_level": "High",
            "destructive": False,
            "sensitive": True,
            "finding_type": "Permission Combination Risk",
            "permissions": [
                "read_documents",
                "share_documents"
            ],
            "reason": (
                "The agent can read documents and share them "
                "externally, creating a potential document "
                "exposure risk."
            )
        })

    # Rule 2: Customer data exposure
    if {
        "read_customer_data",
        "send_external_email"
    }.issubset(assigned_permissions):

        risk_report.append({
            "permission_id": "combination_customer_data_exposure",
            "risk_level": "Critical",
            "destructive": False,
            "sensitive": True,
            "finding_type": "Permission Combination Risk",
            "permissions": [
                "read_customer_data",
                "send_external_email"
            ],
            "reason": (
                "The agent can access sensitive customer data "
                "and send external emails, creating a potential "
                "data-exposure risk."
            )
        })

    return risk_report
