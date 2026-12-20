from src.llm_client import understand_task

task = "Read customer documents and summarize their contents."

assigned_permissions = [
    "read_documents",
    "write_documents",
    "delete_documents",
    "share_documents"
]

result = understand_task(task, assigned_permissions)

print("\n--- AI PERMISSION ANALYSIS ---")
print(result)
