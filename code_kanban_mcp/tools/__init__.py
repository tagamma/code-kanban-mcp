"""
MCP tools for Code Kanban.

This package contains all the MCP tool implementations that Cursor can call
to interact with Kanban boards.

Tools are automatically registered with the MCP server via the @mcp.tool()
decorator in each module.
"""

# AI-NOTE: Import tool modules to ensure they're loaded and registered
# This triggers the @mcp.tool() decorators which register the tools
from . import boards
from . import cards

# AI-NOTE: These imports ensure all tools are registered when the package loads
__all__ = ["boards", "cards"]
