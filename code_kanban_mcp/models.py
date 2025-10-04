"""
Pydantic models for Code Kanban data structures.

These models match the API contract defined in API_CONTRACT.md and provide
type safety and validation for data exchanged with the extension API.
"""

from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field


class Card(BaseModel):
    """
    A card represents a single task or item on a Kanban board.
    """

    id: str
    title: str = Field(..., max_length=200)
    description: str = Field(default="", max_length=2000)
    column_id: str = Field(..., alias="columnId")
    board_id: str = Field(..., alias="boardId")
    tags: List[str] = Field(default_factory=list)
    order: int = 0
    created_at: datetime = Field(..., alias="createdAt")
    updated_at: datetime = Field(..., alias="updatedAt")

    class Config:
        populate_by_name = True  # AI-NOTE: Allow both snake_case and camelCase


class Column(BaseModel):
    """
    A column represents a stage in the Kanban workflow (e.g., TODO, In Progress, Done).
    """

    id: str
    title: str = Field(..., max_length=100)
    board_id: str = Field(..., alias="boardId")
    order: int = 0
    cards: List[Card] = Field(default_factory=list)

    class Config:
        populate_by_name = True


class Board(BaseModel):
    """
    A board represents a complete Kanban board with columns and cards.
    """

    id: str
    title: str = Field(..., max_length=100)
    description: str = Field(default="", max_length=500)
    created_at: datetime = Field(..., alias="createdAt")
    updated_at: datetime = Field(..., alias="updatedAt")
    columns: List[Column] = Field(default_factory=list)

    class Config:
        populate_by_name = True


class BoardMetadata(BaseModel):
    """
    Board metadata without columns/cards (used for listing boards).
    """

    id: str
    title: str
    description: str = ""
    created_at: datetime = Field(..., alias="createdAt")
    updated_at: datetime = Field(..., alias="updatedAt")

    class Config:
        populate_by_name = True


# AI-NOTE: Request/response models for API calls


class CreateBoardRequest(BaseModel):
    """Request body for creating a new board."""

    title: str = Field(..., max_length=100)
    description: str = Field(default="", max_length=500)
    columns: List[dict] = Field(
        default_factory=lambda: [
            {"title": "TODO"},
            {"title": "In Progress"},
            {"title": "Done"},
        ]
    )


class CreateCardRequest(BaseModel):
    """Request body for creating a new card."""

    title: str = Field(..., max_length=200)
    description: str = Field(default="", max_length=2000)
    column_id: str = Field(..., alias="columnId")
    tags: List[str] = Field(default_factory=list)

    class Config:
        populate_by_name = True


class UpdateCardRequest(BaseModel):
    """Request body for updating a card."""

    title: Optional[str] = Field(None, max_length=200)
    description: Optional[str] = Field(None, max_length=2000)
    tags: Optional[List[str]] = None

    class Config:
        populate_by_name = True


class MoveCardRequest(BaseModel):
    """Request body for moving a card to a different column."""

    column_id: str = Field(..., alias="columnId")

    class Config:
        populate_by_name = True


class UpdateBoardRequest(BaseModel):
    """Request body for updating a board."""

    title: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = Field(None, max_length=500)

    class Config:
        populate_by_name = True


