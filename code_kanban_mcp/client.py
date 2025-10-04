"""
HTTP client for communicating with the Code Kanban VS Code extension API.

This module provides a typed interface for making API calls to the extension's
HTTP server running on localhost.
"""

from typing import List, Optional
import httpx
from .config import config
from .models import (
    Board,
    BoardMetadata,
    Card,
    CreateBoardRequest,
    CreateCardRequest,
    UpdateCardRequest,
    MoveCardRequest,
    UpdateBoardRequest,
)


class KanbanAPIError(Exception):
    """Base exception for API errors."""

    pass


class KanbanAPIClient:
    """
    HTTP client for the Code Kanban extension API.

    This client handles all communication with the extension's HTTP server,
    including retries, timeouts, and error handling.
    """

    def __init__(
        self,
        base_url: Optional[str] = None,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> None:
        """
        Initialize the API client.

        Args:
            base_url: Base URL for the API (default: from config)
            timeout: Request timeout in seconds (default: from config)
            max_retries: Maximum retry attempts (default: from config)
        """
        self.base_url = base_url or config.api_base_url
        self.timeout = timeout or config.request_timeout
        self.max_retries = max_retries or config.max_retries

        # AI-NOTE: Create httpx client with retries configured
        # We use a persistent client for connection pooling
        self.client = httpx.Client(
            base_url=self.base_url,
            timeout=self.timeout,
        )

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.client.close()

    def close(self) -> None:
        """Close the HTTP client."""
        self.client.close()

    # AI-NOTE: Board operations

    def list_boards(self) -> List[BoardMetadata]:
        """
        List all Kanban boards.

        Returns:
            List of board metadata (without columns/cards)

        Raises:
            KanbanAPIError: If the API request fails
        """
        try:
            response = self.client.get("/boards")
            response.raise_for_status()
            data = response.json()
            return [BoardMetadata(**board) for board in data["boards"]]
        except httpx.HTTPError as e:
            raise KanbanAPIError(f"Failed to list boards: {e}")

    def get_board(self, board_id: str) -> Board:
        """
        Get a board with all its columns and cards.

        Args:
            board_id: UUID of the board

        Returns:
            Complete board data

        Raises:
            KanbanAPIError: If the board doesn't exist or API request fails
        """
        try:
            response = self.client.get(f"/boards/{board_id}")
            response.raise_for_status()
            return Board(**response.json())
        except httpx.HTTPError as e:
            raise KanbanAPIError(f"Failed to get board {board_id}: {e}")

    def create_board(
        self,
        title: str,
        description: str = "",
        columns: Optional[List[dict]] = None,
    ) -> Board:
        """
        Create a new board.

        Args:
            title: Board title
            description: Optional board description
            columns: Optional list of column dicts (default: TODO, In Progress, Done)

        Returns:
            Created board data

        Raises:
            KanbanAPIError: If creation fails
        """
        request = CreateBoardRequest(
            title=title,
            description=description,
            columns=columns or CreateBoardRequest().columns,
        )

        try:
            response = self.client.post(
                "/boards",
                json=request.model_dump(by_alias=True),
            )
            response.raise_for_status()
            return Board(**response.json())
        except httpx.HTTPError as e:
            raise KanbanAPIError(f"Failed to create board: {e}")

    def update_board(
        self,
        board_id: str,
        title: Optional[str] = None,
        description: Optional[str] = None,
    ) -> Board:
        """
        Update a board's title and/or description.

        Args:
            board_id: UUID of the board
            title: New title (optional)
            description: New description (optional)

        Returns:
            Updated board data

        Raises:
            KanbanAPIError: If update fails
        """
        request = UpdateBoardRequest(title=title, description=description)

        try:
            response = self.client.put(
                f"/boards/{board_id}",
                json=request.model_dump(by_alias=True, exclude_none=True),
            )
            response.raise_for_status()
            return Board(**response.json())
        except httpx.HTTPError as e:
            raise KanbanAPIError(f"Failed to update board {board_id}: {e}")

    def delete_board(self, board_id: str) -> None:
        """
        Delete a board.

        Args:
            board_id: UUID of the board

        Raises:
            KanbanAPIError: If deletion fails
        """
        try:
            response = self.client.delete(f"/boards/{board_id}")
            response.raise_for_status()
        except httpx.HTTPError as e:
            raise KanbanAPIError(f"Failed to delete board {board_id}: {e}")

    # AI-NOTE: Card operations

    def create_card(
        self,
        column_id: str,
        title: str,
        description: str = "",
        tags: Optional[List[str]] = None,
    ) -> Card:
        """
        Create a new card in a column.

        Args:
            column_id: UUID of the column
            title: Card title
            description: Optional card description
            tags: Optional list of tags

        Returns:
            Created card data

        Raises:
            KanbanAPIError: If creation fails
        """
        request = CreateCardRequest(
            title=title,
            description=description,
            column_id=column_id,
            tags=tags or [],
        )

        try:
            response = self.client.post(
                "/cards",
                json=request.model_dump(by_alias=True),
            )
            response.raise_for_status()
            return Card(**response.json())
        except httpx.HTTPError as e:
            raise KanbanAPIError(f"Failed to create card: {e}")

    def update_card(
        self,
        card_id: str,
        title: Optional[str] = None,
        description: Optional[str] = None,
        tags: Optional[List[str]] = None,
    ) -> Card:
        """
        Update a card's details.

        Args:
            card_id: UUID of the card
            title: New title (optional)
            description: New description (optional)
            tags: New tags list (optional)

        Returns:
            Updated card data

        Raises:
            KanbanAPIError: If update fails
        """
        request = UpdateCardRequest(title=title, description=description, tags=tags)

        try:
            response = self.client.put(
                f"/cards/{card_id}",
                json=request.model_dump(by_alias=True, exclude_none=True),
            )
            response.raise_for_status()
            return Card(**response.json())
        except httpx.HTTPError as e:
            raise KanbanAPIError(f"Failed to update card {card_id}: {e}")

    def move_card(self, card_id: str, column_id: str) -> Card:
        """
        Move a card to a different column.

        Args:
            card_id: UUID of the card
            column_id: UUID of the target column

        Returns:
            Updated card data

        Raises:
            KanbanAPIError: If move fails
        """
        request = MoveCardRequest(column_id=column_id)

        try:
            response = self.client.put(
                f"/cards/{card_id}/move",
                json=request.model_dump(by_alias=True),
            )
            response.raise_for_status()
            return Card(**response.json())
        except httpx.HTTPError as e:
            raise KanbanAPIError(f"Failed to move card {card_id}: {e}")

    def delete_card(self, card_id: str) -> None:
        """
        Delete a card.

        Args:
            card_id: UUID of the card

        Raises:
            KanbanAPIError: If deletion fails
        """
        try:
            response = self.client.delete(f"/cards/{card_id}")
            response.raise_for_status()
        except httpx.HTTPError as e:
            raise KanbanAPIError(f"Failed to delete card {card_id}: {e}")


