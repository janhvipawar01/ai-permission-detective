import json
from src.llm_client import generate_response


def understand_task(task, permission_catalogue):
    """
    Understand the user's task and identify the minimum
    permissions required to complete it.
    """

    # Build the available permissions dynamically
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

    # Ask Qwen to analyse the task
    response_text = generate_response(prompt)

    # Convert the JSON response into a Python dictionary
    result = json.loads(response_text)

    # Validate the permission list
    required_permissions = result.get("required_permissions")

    if not isinstance(required_permissions, list):
        raise ValueError("LLM returned an invalid permission list.")

    if not all(
        isinstance(permission, str)
        for permission in required_permissions
    ):
        raise ValueError("LLM returned a non-string permission ID.")

    # Remove duplicate permissions
    required_permissions = list(dict.fromkeys(required_permissions))

    # Validate permission IDs against the catalogue
    valid_permissions = {
        permission["id"]
        for permission in permission_catalogue
    }

    invalid_permissions = set(required_permissions) - valid_permissions

    if invalid_permissions:
        raise ValueError(
            f"LLM returned unknown permissions: {sorted(invalid_permissions)}"
        )

    # Validate the explanation
    
    # Validate task intent
    if not isinstance(result.get("task_intent"), str):
        raise ValueError("LLM returned an invalid task intent.")

    # Validate actions
    if not isinstance(result.get("actions"), list):
        raise ValueError("LLM returned an invalid actions list.")

    if not all(isinstance(action, str) for action in result["actions"]):
        raise ValueError("LLM returned a non-string action.")

    # Validate resources
    if not isinstance(result.get("resources"), list):
        raise ValueError("LLM returned an invalid resources list.")

    if not all(isinstance(resource, str) for resource in result["resources"]):
        raise ValueError("LLM returned a non-string resource.")

    # Validate explanation
    if not isinstance(result.get("reason"), str):
        raise ValueError("LLM returned an invalid reason.")

    # Store validated permissions
    result["required_permissions"] = required_permissions

    return result

