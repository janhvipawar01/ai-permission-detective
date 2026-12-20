import asyncio
import json
import ollama

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from src.llm_client import MODEL_NAME


async def main():

    # Start the MCP server
    server_params = StdioServerParameters(
        command="python",
        args=["permission_mcp_server.py"]
    )

    async with stdio_client(server_params) as (read_stream, write_stream):

        async with ClientSession(read_stream, write_stream) as session:

            await session.initialize()

            # Discover MCP tools
            mcp_tools = await session.list_tools()

            # Convert MCP tool definitions to Ollama format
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

            print("\n===== MCP TOOLS DISCOVERED =====")
            print([tool["function"]["name"] for tool in ollama_tools])

            # Ask Qwen to inspect a permission
            messages = [
                {
                    "role": "user",
                    "content": (
                        "Use the get_permission_details tool to inspect "
                        "delete_documents. Tell me its risk level and "
                        "whether it is destructive."
                    )
                }
            ]

            response = ollama.chat(
                model=MODEL_NAME,
                messages=messages,
                tools=ollama_tools,
                options={"temperature": 0}
            )

            message = response["message"]
            messages.append(message)

            # Execute Qwen's requested MCP tool
            for tool_call in message.get("tool_calls") or []:

                function_name = tool_call["function"]["name"]
                arguments = tool_call["function"]["arguments"]

                print("\n===== QWEN REQUESTED MCP TOOL =====")
                print(function_name, arguments)

                result = await session.call_tool(
                    function_name,
                    arguments=arguments
                )

                tool_result = []

                for content in result.content:
                    if content.type == "text":
                        tool_result.append(content.text)

                messages.append({
                    "role": "tool",
                    "name": function_name,
                    "content": "\n".join(tool_result)
                })

            # Send MCP result back to Qwen
            final_response = ollama.chat(
                model=MODEL_NAME,
                messages=messages,
                tools=ollama_tools,
                options={"temperature": 0}
            )

            print("\n===== QWEN FINAL ANSWER =====")
            print(final_response["message"]["content"])


if __name__ == "__main__":
    asyncio.run(main())
