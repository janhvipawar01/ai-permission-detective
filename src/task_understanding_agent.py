import json
from src.llm_client import generate_response


def understand_task(task, permission_catalogue):
    """
    Understand the user's task and identify the minimum
    permissions required to complete it.
    """

    available_permissions = "\n".join(
        f'- {permission["id"]}: {permission["description"]}'
        for permission in permission_catalogue
    )

    prompt = f"""
You are a strict application permission analyst.

Your job is to identify the minimum permissions
necessary to perform the user's task.

AVAILABLE PERMISSIONS:
{available_permissions}

RULES:
1. Determine permissions from the task only.
2. Include only permissions that are necessary.
3. Reading documents requires read_documents.
4. Summarizing documents requires read_documents.
5. Summarizing does not require write_documents.
6. Creating or modifying documents requires write_documents.
7. Deleting documents requires delete_documents.
8. Sharing documents requires share_documents.
9. Do not include permissions just because they are available.
10. Never invent permission IDs.
11. Return valid JSON only.

USER TASK:
{task}

Return exactly this JSON structure:

{{
    "task_intent": "Short description of the user's goal",
    "actions": ["action_1", "action_2"],
    "resources": ["resource_1"],
    "required_permissions": ["permission_id"],
    "reason": "Explain why these permissions are required."
}}
"""

    # Step 1: Get the response from Qwen
    response_text = generate_response(prompt)

    # Step 2: Convert the response into JSON
    try:
        result = json.loads(response_text)
    except json.JSONDecodeError as error:
        raise ValueError(
            "LLM returned invalid JSON."
        ) from error

    # Step 3: Check whether the response is a dictionary
    if not isinstance(result, dict):
        raise ValueError("LLM response must be a JSON object.")

    # Step 4: Check whether all required fields exist
    required_fields = [
        "task_intent",
        "actions",
        "resources",
        "required_permissions",
        "reason"
    ]

    for field in required_fields:
        if field not in result:
            raise ValueError(
                f"LLM response is missing the field: {field}"
            )

    # Step 5: Validate task intent
    if not isinstance(result["task_intent"], str) or not result["task_intent"].strip():
        raise ValueError("LLM returned an invalid task intent.")

    # Step 6: Validate actions
    if not isinstance(result["actions"], list):
        raise ValueError("LLM returned an invalid actions list.")

    if not all(
        isinstance(action, str) and action.strip()
        for action in result["actions"]
    ):
        raise ValueError("LLM returned an invalid action.")

    # Step 7: Validate resources
    if not isinstance(result["resources"], list):
        raise ValueError("LLM returned an invalid resources list.")

    if not all(
        isinstance(resource, str) and resource.strip()
        for resource in result["resources"]
    ):
        raise ValueError("LLM returned an invalid resource.")

    # Step 8: Validate required permissions
    required_permissions = result["required_permissions"]

    if not isinstance(required_permissions, list):
        raise ValueError("LLM returned an invalid permission list.")

    if not all(
        isinstance(permission, str) and permission.strip()
        for permission in required_permissions
    ):
        raise ValueError("LLM returned an invalid permission ID.")

    # Step 9: Remove duplicate permissions
    required_permissions = list(dict.fromkeys(required_permissions))

    # Step 10: Check permission IDs against the catalogue
    valid_permissions = {
        permission["id"]
        for permission in permission_catalogue
    }

    invalid_permissions = set(required_permissions) - valid_permissions

    if invalid_permissions:
        raise ValueError(
            f"LLM returned unknown permissions: {sorted(invalid_permissions)}"
        )

    # Step 11: Validate explanation
    if not isinstance(result["reason"], str) or not result["reason"].strip():
        raise ValueError("LLM returned an invalid explanation.")

    # Step 12: Store validated permissions
    result["required_permissions"] = required_permissions

    return result
