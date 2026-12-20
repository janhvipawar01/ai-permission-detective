def audit_permissions(required_permissions, assigned_permissions, permission_catalogue):
    """
    Compare required permissions against assigned permissions
    and generate structured security findings.
    """

    # Convert lists into sets for comparison
    required = set(required_permissions)
    assigned = set(assigned_permissions)
    # Create a lookup dictionary for permission metadata
    permission_lookup = {
        permission["id"]: permission
        for permission in permission_catalogue
    }

    valid = set(permission_lookup.keys())

    findings = []

    # 1. Detect invalid permissions
    invalid_permissions = assigned - valid

    # 2. Detect excessive permissions
    excessive_permissions = (assigned & valid) - required

    # 3. Detect missing permissions
    missing_permissions = required - assigned

    # Generate findings for invalid permissions
    for permission in sorted(invalid_permissions):
        findings.append({
            "permission": permission,
            "finding_type": "Invalid Permission",
            "severity": 'High',
            "description": (
                f"'{permission}' does not exist in the permission catalogue."
            )
        })

    # Generate findings for excessive permissions
    for permission in sorted(excessive_permissions):
        permission_details = permission_lookup[permission]

        destructive = permission_details["destructive"]
        sensitive = permission_details["sensitive"]

        risk_reasons = []

        if destructive:
            risk_reasons.append("allows destructive actions")

        if sensitive:
            risk_reasons.append("involves sensitive data")

        if not risk_reasons:
            risk_reasons.append("provides access beyond what the task requires")

        findings.append({
            "permission": permission,
            "finding_type": "Excessive Permission",
            "severity": permission_lookup[permission]["risk"].capitalize(),
            "destructive": destructive,
            "sensitive": sensitive,
            "description": (
                f"'{permission}' is assigned but not required "
                f"for the intended task. It {', and '.join(risk_reasons)}."
            )
        })

    # Generate findings for missing permissions
    for permission in sorted(missing_permissions):
        findings.append({
            "permission": permission,
            "finding_type": "Missing Permission",
            "severity": "Medium",
            "description": (
                f"'{permission}' is required but has not been assigned."
            )
        })

    # Calculate risk summary
    risk_summary = {
        "invalid_count": len(invalid_permissions),
        "excessive_count": len(excessive_permissions),
        "missing_count": len(missing_permissions),
        "total_findings": len(findings)
    }

    # Return structured audit report
    return {
        "required_permissions": sorted(required),
        "assigned_permissions": sorted(assigned),
        "findings": findings,
        "risk_summary": risk_summary
    }
