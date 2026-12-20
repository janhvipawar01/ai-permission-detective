import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():

    # Define how to start our MCP server
    server_params = StdioServerParameters(
        command="python",
        args=["permission_mcp_server.py"]
    )

    # Connect to the MCP server
    async with stdio_client(server_params) as (read_stream, write_stream):

        async with ClientSession(read_stream, write_stream) as session:

            # Initialize the connection
            await session.initialize()

            print("\n===== MCP SERVER CONNECTED =====")

            # Discover available tools
            tools = await session.list_tools()

            print("\n===== AVAILABLE MCP TOOLS =====")

            for tool in tools.tools:
                print(tool.name)

            # Call the permission lookup tool
            result = await session.call_tool(
            "get_assigned_permission_details",
            arguments={
                "permission_ids": [
                    "read_documents",
                    "write_documents",
                    "delete_documents",
                    "share_documents"
                ]
            }
        )

            print("\n===== TOOL RESULT =====")

            for content in result.content:
                if content.type == "text":
                    print(content.text)


if __name__ == "__main__":
    asyncio.run(main())
