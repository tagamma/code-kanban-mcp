"""
MCP tools for card management.

These tools allow Cursor to create, update, move, and delete cards on Kanban boards.
"""

from typing import Optional, List
from ..server import mcp


@mcp.tool()
def create_card(
    column_id: str,
    title: str,
    description: str = "",
    tags: Optional[List[str]] = None,
) -> dict:
    """
    Create a new card in a column.

    Adds a new task card to the specified column. Cards represent individual
    tasks or work items on your Kanban board.

    Args:
        column_id: The UUID of the column to add the card to
        title: The title/summary of the task
        description: Optional detailed description of the task
        tags: Optional list of tags for categorization (e.g., ["bug", "urgent"])

    Returns:
        The created card data

    Example:
        create_card("col-1", "Fix login bug", "Users can't login on mobile", ["bug", "mobile"])
    """
    # AI-NOTE: Placeholder implementation - returns dummy data
    return {
        "id": "new-card-id",
        "title": title,
        "description": description,
        "columnId": column_id,
        "tags": tags or [],
    }


@mcp.tool()
def update_card(
    card_id: str,
    title: Optional[str] = None,
    description: Optional[str] = None,
    tags: Optional[List[str]] = None,
) -> dict:
    """
    Update a card's details.

    Modify the title, description, or tags of an existing card.
    Only the fields you specify will be updated.

    Args:
        card_id: The UUID of the card to update
        title: New title (optional)
        description: New description (optional)
        tags: New tags list (optional, replaces existing tags)

    Returns:
        The updated card data

    Example:
        update_card("card-1", title="Fix login bug [URGENT]", tags=["bug", "urgent", "mobile"])
    """
    # AI-NOTE: Placeholder implementation - returns dummy data
    return {
        "id": card_id,
        "title": title or "Updated Card",
        "description": description or "Updated description",
        "tags": tags or [],
    }


@mcp.tool()
def move_card(card_id: str, target_column_id: str) -> dict:
    """
    Move a card to a different column.

    Changes the column (status) of a card. This is how you move cards
    from TODO to In Progress to Done, etc.

    Args:
        card_id: The UUID of the card to move
        target_column_id: The UUID of the destination column

    Returns:
        The updated card data

    Example:
        move_card("card-1", "col-3")  # Move card to "Done" column
    """
    # AI-NOTE: Placeholder implementation - returns dummy data
    return {
        "id": card_id,
        "title": "Moved Card",
        "columnId": target_column_id,
    }


@mcp.tool()
def delete_card(card_id: str) -> dict:
    """
    Delete a card.

    Permanently removes a card from the board. Use with caution as
    this cannot be undone.

    Args:
        card_id: The UUID of the card to delete

    Returns:
        Confirmation message
    """
    # AI-NOTE: Placeholder implementation - returns dummy data
    return {
        "success": True,
        "message": f"Card {card_id} deleted successfully",
    }


@mcp.tool()
def search_cards(query: str, board_id: Optional[str] = None) -> dict:
    """
    Search for cards by title or description.

    Find cards that match the search query. Optionally limit the search
    to a specific board.

    Args:
        query: Search terms to look for in card titles and descriptions
        board_id: Optional board ID to limit search scope

    Returns:
        List of matching cards

    Example:
        search_cards("bug", "board-1")  # Find all bug-related cards in board-1
    """
    # AI-NOTE: Placeholder implementation - returns dummy data
    return {
        "cards": [
            {
                "id": "card-1",
                "title": "Fix API bug",
                "description": f"Card matching: {query}",
                "boardId": board_id or "board-1",
                "columnId": "col-1",
                "tags": ["bug"],
            }
        ]
    }


@mcp.tool()
def filter_cards_by_tag(tag: str, board_id: Optional[str] = None) -> dict:
    """
    Get all cards with a specific tag.

    Retrieve cards filtered by tag. Useful for finding all cards of a
    certain type (e.g., all "bug" cards or all "urgent" cards).

    Args:
        tag: The tag to filter by
        board_id: Optional board ID to limit search scope

    Returns:
        List of cards with the specified tag

    Example:
        filter_cards_by_tag("urgent")  # Find all urgent cards
    """
    # AI-NOTE: Placeholder implementation - returns dummy data
    return {
        "cards": [
            {
                "id": "card-1",
                "title": f"Card with tag: {tag}",
                "description": "Example card",
                "boardId": board_id or "board-1",
                "columnId": "col-1",
                "tags": [tag],
            }
        ]
    }


@mcp.tool()
def get_board_summary(board_id: str) -> dict:
    """
    Get a quick summary of a board's status.

    Returns a high-level overview of the board including card counts
    per column and total card count.

    Args:
        board_id: The UUID of the board

    Returns:
        Board summary with statistics

    Example:
        get_board_summary("board-1")
    """
    # AI-NOTE: Placeholder implementation - returns dummy data
    return {
        "boardId": board_id,
        "title": "Development Tasks",
        "totalCards": 5,
        "columnSummary": [
            {"column": "TODO", "count": 3},
            {"column": "In Progress", "count": 2},
            {"column": "Done", "count": 0},
        ],
    }


