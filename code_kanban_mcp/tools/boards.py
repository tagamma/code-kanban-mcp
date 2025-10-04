"""
MCP tools for board management.

These tools allow Cursor to list, create, view, and manage Kanban boards.
"""

from typing import Optional
from ..server import mcp


@mcp.tool()
def list_boards() -> dict:
    """
    List all Kanban boards.

    Returns a list of all available boards with their basic information.
    Use this to see what boards exist before performing other operations.

    Returns:
        Dictionary with list of boards
    """
    # AI-NOTE: Placeholder implementation - returns dummy data
    return {
        "boards": [
            {
                "id": "board-1",
                "title": "Development Tasks",
                "description": "Main development board",
            },
            {
                "id": "board-2",
                "title": "Backlog",
                "description": "Future work and ideas",
            },
        ]
    }


@mcp.tool()
def get_board(board_id: str) -> dict:
    """
    Get detailed information about a specific board.

    Retrieves a board with all its columns and cards. Use this to see
    the current state of a board before making changes.

    Args:
        board_id: The UUID of the board to retrieve

    Returns:
        Complete board data with columns and cards
    """
    # AI-NOTE: Placeholder implementation - returns dummy data
    return {
        "id": board_id,
        "title": "Development Tasks",
        "description": "Main development board",
        "columns": [
            {
                "id": "col-1",
                "title": "TODO",
                "cards": [
                    {
                        "id": "card-1",
                        "title": "Implement authentication",
                        "description": "Add user login system",
                        "tags": ["backend", "priority-high"],
                    }
                ],
            },
            {
                "id": "col-2",
                "title": "In Progress",
                "cards": [
                    {
                        "id": "card-2",
                        "title": "Fix API bug",
                        "description": "Resolve timeout issue",
                        "tags": ["bug"],
                    }
                ],
            },
            {
                "id": "col-3",
                "title": "Done",
                "cards": [],
            },
        ],
    }


@mcp.tool()
def create_board(
    title: str,
    description: str = "",
    columns: Optional[list] = None,
) -> dict:
    """
    Create a new Kanban board.

    Creates a new board with the specified title and optional description.
    You can also specify custom columns, or default columns (TODO, In Progress, Done)
    will be created automatically.

    Args:
        title: The title of the new board
        description: Optional description of the board's purpose
        columns: Optional list of column names (defaults to TODO, In Progress, Done)

    Returns:
        The created board data

    Example:
        create_board("Sprint 1", "Q1 2025 sprint", ["Backlog", "Working", "Review", "Done"])
    """
    # AI-NOTE: Placeholder implementation - returns dummy data
    if columns is None:
        columns = ["TODO", "In Progress", "Done"]

    return {
        "id": "new-board-id",
        "title": title,
        "description": description,
        "columns": [
            {"id": f"col-{i}", "title": col, "cards": []}
            for i, col in enumerate(columns)
        ],
    }


@mcp.tool()
def update_board(
    board_id: str,
    title: Optional[str] = None,
    description: Optional[str] = None,
) -> dict:
    """
    Update a board's title or description.

    Modify the metadata of an existing board. You can update the title,
    description, or both.

    Args:
        board_id: The UUID of the board to update
        title: New title (optional)
        description: New description (optional)

    Returns:
        The updated board data
    """
    # AI-NOTE: Placeholder implementation - returns dummy data
    return {
        "id": board_id,
        "title": title or "Updated Board",
        "description": description or "Updated description",
        "columns": [],
    }


@mcp.tool()
def delete_board(board_id: str) -> dict:
    """
    Delete a board.

    Permanently removes a board and all its columns and cards.
    Use with caution as this cannot be undone.

    Args:
        board_id: The UUID of the board to delete

    Returns:
        Confirmation message
    """
    # AI-NOTE: Placeholder implementation - returns dummy data
    return {
        "success": True,
        "message": f"Board {board_id} deleted successfully",
    }


