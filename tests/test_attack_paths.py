from src.attack_path_analyzer import analyze_attack_paths


def test_customer_data_attack_path():

    permission_analysis = [
        {"permission_id": "read_customer_data"},
        {"permission_id": "send_external_email"}
    ]

    result = analyze_attack_paths(permission_analysis)

    assert len(result) == 1
    assert result[0]["path_type"] == "Customer Data Exposure"

    print("Test 1 Passed: Customer data attack path detected.")


def test_document_attack_path():

    permission_analysis = [
        {"permission_id": "read_documents"},
        {"permission_id": "share_documents"}
    ]

    result = analyze_attack_paths(permission_analysis)

    assert len(result) == 1
    assert result[0]["path_type"] == "Document Exposure"

    print("Test 2 Passed: Document exposure attack path detected.")


if __name__ == "__main__":

    print("\n===== NETWORKX ATTACK PATH TESTS =====")

    test_customer_data_attack_path()
    test_document_attack_path()

    print("\nAll attack-path tests passed!")
