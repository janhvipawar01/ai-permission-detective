import ollama

MODEL_NAME = "qwen2.5:3b"


def generate_response(prompt):
    """
    Send a prompt to the local Qwen model
    and return its response.
    """

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        format="json",
        options={
            "temperature": 0
        }
    )

    return response["message"]["content"]
