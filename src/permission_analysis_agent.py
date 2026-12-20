import asyncio
import ollama

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from src.llm_client import MODEL_NAME


async def analyze_permissions_async(
    required_permissions,
    assigned_permissions
):

    # Start the MCP server
    server_params = StdioServerParameters(
        command="python",
        args=["permission_mcp_server.py"]
    )

    async with stdio_client(server_params) as (read_stream, write_stream):

        async with ClientSession(read_stream, write_stream) as session:

            # Connect to MCP server
            await session.initialize()

            # Discover available MCP tools
            mcp_tools = await session.list_tools()

            ollama_tools = []

            for tool in mcp_tools.tools:
                ollama_tools.append({
                    "type": "function",
                    "function": {
                        "name": tool.name,
                        "description": tool.description or "",
                        "parameters": tool.inputSchema
                    }
                })

            # Ask Qwen to inspect all assigned permissions
            messages = [
                {
                    "role": "user",
                    "content": f"""
You are a permission inspection assistant.

Required permissions:
{required_permissions}

Assigned permissions:
{assigned_permissions}

Call get_assigned_permission_details exactly once.

Pass every permission ID from the assigned permissions list.

Do not omit any permission.
"""
                }
            ]

            # Qwen decides which MCP tool to call
            response = ollama.chat(
                model=MODEL_NAME,
                messages=messages,
                tools=ollama_tools,
                options={"temperature": 0}
            )

            message = response["message"]
            tool_calls = message.get("tool_calls") or []

            if not tool_calls:
                raise RuntimeError(
                    "Qwen did not request an MCP tool."
                )

            messages.append(message)

            permission_details = {}

            # Execute the MCP tool requested by Qwen
            for tool_call in tool_calls:

                function_name = tool_call["function"]["name"]
                arguments = tool_call["function"]["arguments"]

                if function_name != "get_assigned_permission_details":
                    raise ValueError(
                        f"Unexpected MCP tool: {function_name}"
                    )

                requested_ids = arguments["permission_ids"]

                if set(requested_ids) != set(assigned_permissions):
                    raise ValueError(
                        "Qwen did not include every assigned permission."
                    )

                result = await session.call_tool(
                    function_name,
                    arguments=arguments
                )

                for content in result.content:

                    if content.type == "text":
                        import json
                        response_data = json.loads(content.text)

                        details_list = response_data["permissions"]

                        for details in details_list:
                            if "error" not in details:
                                permission_details[details["id"]] = details

                # Send MCP result back to Qwen
                messages.append({
                    "role": "tool",
                    "name": function_name,
                    "content": str(permission_details)
                })

            # Ask Qwen to summarize the results
            final_response = ollama.chat(
                model=MODEL_NAME,
                messages=messages,
                tools=ollama_tools,
                options={"temperature": 0}
            )

            print("\n===== QWEN MCP RESPONSE =====")
            print(final_response["message"].get("content", ""))

            # Python determines which permissions are required
            permission_analysis = []

            for permission_id in assigned_permissions:

                details = permission_details.get(permission_id)

                if not details:
                    raise ValueError(
                        f"Missing permission details: {permission_id}"
                    )

                permission_analysis.append({
                    "permission_id": permission_id,
                    "required": permission_id in required_permissions,
                    "risk": details["risk"],
                    "destructive": details["destructive"],
                    "sensitive": details["sensitive"]
                })

            return permission_analysis


def analyze_permissions(
    required_permissions,
    assigned_permissions,
    permission_catalogue
):
    """
    Synchronous wrapper used by main.py.
    """

    return asyncio.run(
        analyze_permissions_async(
            required_permissions,
            assigned_permissions
        )
    )
