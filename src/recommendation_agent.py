def generate_recommendations(permission_analysis, risk_report):

    recommendations = []

    # Create a lookup for risk details
    risk_lookup = {
        risk["permission_id"]: risk
        for risk in risk_report
    }

    for permission in permission_analysis:

        permission_id = permission["permission_id"]

        if permission["required"]:
            recommendation = "Keep"
            reason = "This permission is required for the assigned task."

        else:
            recommendation = "Remove"
            risk_details = risk_lookup.get(permission_id)

            reason = (
                f"This permission is unnecessary. "
                f"Risk level: {risk_details['risk_level']}. "
                f"{risk_details['reason']}."
            )

        recommendations.append({
            "permission_id": permission_id,
            "recommendation": recommendation,
            "reason": reason
        })

    return recommendations