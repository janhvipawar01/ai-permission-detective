import ollama

from src.llm_client import MODEL_NAME


tools = [
    {
        "type": "function",
        "function": {
            "name": "get_permission_details",
            "description": "Get details of a permission.",
            "parameters": {
                "type": "object",
                "properties": {
                    "permission_id": {
                        "type": "string"
                    }
                },
                "required": ["permission_id"]
            }
        }
    }
]

response = ollama.chat(
    model=MODEL_NAME,
    messages=[
        {
            "role": "user",
            "content": "Call get_permission_details for read_documents."
        }
    ],
    tools=tools,
    options={"temperature": 0}
)

print("\n===== TEST RESULT =====")
print(response["message"])
