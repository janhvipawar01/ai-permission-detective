from src.risk_assessment_agent import assess_risks


def test_document_exposure():

    permission_analysis = [
        {
            "permission_id": "read_documents",
            "required": True,
            "risk": "low",
            "destructive": False,
            "sensitive": False
        },
        {
            "permission_id": "share_documents",
            "required": False,
            "risk": "high",
            "destructive": False,
            "sensitive": True
        }
    ]

    result = assess_risks(permission_analysis)

    combination_found = any(
        item.get("permission_id") == "combination_document_exposure"
        for item in result
    )

    assert combination_found

    print("Test 1 Passed: Document exposure combination detected.")


def test_customer_data_exposure():

    permission_analysis = [
        {
            "permission_id": "read_customer_data",
            "required": True,
            "risk": "high",
            "destructive": False,
            "sensitive": True
        },
        {
            "permission_id": "send_external_email",
            "required": False,
            "risk": "high",
            "destructive": False,
            "sensitive": True
        }
    ]

    result = assess_risks(permission_analysis)

    combination_found = any(
        item.get("permission_id") == "combination_customer_data_exposure"
        for item in result
    )

    assert combination_found

    print("Test 2 Passed: Customer data exposure combination detected.")


if __name__ == "__main__":

    print("\n===== PERMISSION COMBINATION TESTS =====")

    test_document_exposure()
    test_customer_data_exposure()

    print("\nAll combination tests passed!")
