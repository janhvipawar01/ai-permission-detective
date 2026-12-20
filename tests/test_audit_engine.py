
import json

from src.audit_engine import audit_permissions


# Load the complete permission catalogue
with open("data/permission_catalog.json", "r") as file:
    permission_catalogue = json.load(file)["permissions"]


# Test Scenario 1: Excessive permissions
def test_excessive_permissions():

    required_permissions = ["read_documents"]

    assigned_permissions = [
        "read_documents",
        "write_documents",
        "delete_documents",
        "share_documents"
    ]

    result = audit_permissions(
        required_permissions,
        assigned_permissions,
        permission_catalogue
    )

    assert result["risk_summary"]["excessive_count"] == 3
    assert result["risk_summary"]["missing_count"] == 0
    assert result["risk_summary"]["invalid_count"] == 0

    print("Test 1 Passed: Excessive permissions detected.")


# Test Scenario 2: Missing permissions
def test_missing_permissions():

    required_permissions = [
        "read_documents",
        "write_documents"
    ]

    assigned_permissions = ["read_documents"]

    result = audit_permissions(
        required_permissions,
        assigned_permissions,
        permission_catalogue
    )

    assert result["risk_summary"]["missing_count"] == 1
    assert result["risk_summary"]["excessive_count"] == 0

    print("Test 2 Passed: Missing permissions detected.")


# Test Scenario 3: Invalid permissions
def test_invalid_permissions():

    required_permissions = ["read_documents"]

    assigned_permissions = [
        "read_documents",
        "unknown_permission"
    ]

    result = audit_permissions(
        required_permissions,
        assigned_permissions,
        permission_catalogue
    )

    assert result["risk_summary"]["invalid_count"] == 1

    print("Test 3 Passed: Invalid permissions detected.")


# Test Scenario 4: No security issues
def test_no_security_issues():

    required_permissions = ["read_documents"]
    assigned_permissions = ["read_documents"]

    result = audit_permissions(
        required_permissions,
        assigned_permissions,
        permission_catalogue
    )

    assert result["risk_summary"]["total_findings"] == 0

    print("Test 4 Passed: No security issues found.")



# Test Scenario 5: Destructive permission risk classification
def test_destructive_permission():

    required_permissions = ["read_documents"]
    assigned_permissions = ["delete_documents"]

    result = audit_permissions(
        required_permissions,
        assigned_permissions,
        permission_catalogue
    )

    finding = next(
        item for item in result["findings"]
        if item["permission"] == "delete_documents"
    )

    assert finding["severity"] == "Critical"
    assert finding["destructive"] is True
    assert finding["sensitive"] is False

    print("Test 5 Passed: Destructive permission correctly classified.")

# Test Scenario 6: Sensitive permission risk classification
def test_sensitive_permission():

    required_permissions = ["read_documents"]
    assigned_permissions = ["share_documents"]

    result = audit_permissions(
        required_permissions,
        assigned_permissions,
        permission_catalogue
    )

    finding = next(
        item for item in result["findings"]
        if item["permission"] == "share_documents"
    )

    assert finding["severity"] == "High"
    assert finding["destructive"] is False
    assert finding["sensitive"] is True

    print("Test 6 Passed: Sensitive permission correctly classified.")

# Run all test scenarios
if __name__ == "__main__":

    print("\n===== AI PERMISSION DETECTIVE: AUDIT TESTS =====\n")

    test_excessive_permissions()
    test_missing_permissions()
    test_invalid_permissions()
    test_no_security_issues()
    test_destructive_permission()
    test_sensitive_permission()

    print("\n===== ALL TESTS PASSED SUCCESSFULLY =====")