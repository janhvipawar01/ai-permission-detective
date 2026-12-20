import json
from pathlib import Path

from mcp.server.fastmcp import FastMCP

# Create the MCP server
mcp = FastMCP("AI Permission Detective")


# Load the permission catalogue
PROJECT_ROOT = Path(__file__).resolve().parent
CATALOGUE_PATH = PROJECT_ROOT / "data" / "permission_catalog.json"

with open(CATALOGUE_PATH, "r", encoding="utf-8") as file:
    catalogue = json.load(file)

permission_catalogue = catalogue["permissions"]


# MCP Tool 1: Retrieve details of one permission
@mcp.tool()
def get_permission_details(permission_id: str) -> dict:
    """
    Retrieve risk and access details for a permission.
    """

    for permission in permission_catalogue:

        if permission["id"] == permission_id:
            return permission

    return {
        "error": f"Permission '{permission_id}' was not found."
    }


# MCP Tool 2: Retrieve details of multiple permissions
@mcp.tool()
def get_assigned_permission_details(permission_ids: list[str]) -> dict:
    """
    Retrieve details for multiple assigned permissions.
    """

    results = []

    for permission_id in permission_ids:
        details = get_permission_details(permission_id)
        results.append(details)

    return {
        "permissions": results
    }

# Start the MCP server
if __name__ == "__main__":
    mcp.run()
