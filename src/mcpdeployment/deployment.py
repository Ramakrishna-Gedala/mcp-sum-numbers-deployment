# server.py
from mcp.server.fastmcp import FastMCP

# Create an MCP server
mcp = FastMCP("Demo")


# Add an addition tool
@mcp.tool()
def add(numbers: list[int]) -> int:
    """Add a list of numbers"""
    return sum(numbers)