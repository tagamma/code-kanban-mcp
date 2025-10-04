"""
FastMCP server entry point.

This module defines the MCP server and its tools for interacting with
the Code Kanban VS Code extension.
"""

from fastmcp import FastMCP

# AI-NOTE: Initialize FastMCP server with a descriptive name
# This name appears in Cursor's MCP tool listings
mcp = FastMCP("Code Kanban")


def main() -> None:
    """
    Main entry point for the MCP server.

    This function is called when running `code-kanban-mcp` from the command line.
    It starts the FastMCP server and handles STDIO communication with Cursor.
    """
    # AI-NOTE: Import tools to register them with the MCP server
    # This must happen before calling mcp.run()
    from . import tools  # noqa: F401

    # AI-NOTE: FastMCP automatically handles STDIO transport and tool registration
    # Tools are registered via decorators (@mcp.tool()) in the tools/ modules
    mcp.run()


if __name__ == "__main__":
    main()
