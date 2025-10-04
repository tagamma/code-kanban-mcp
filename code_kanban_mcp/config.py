"""
Configuration management for the MCP server.

Handles loading configuration from environment variables and defaults.
"""

import os


class Config:
    """
    Configuration for the Code Kanban MCP server.

    Configuration is loaded from environment variables with sensible defaults.
    """

    def __init__(self) -> None:
        # AI-NOTE: Default API URL assumes extension is running on localhost:3847
        self.api_base_url: str = os.getenv(
            "CODE_KANBAN_API_URL", "http://localhost:3847"
        )

        # AI-NOTE: Timeout for API requests (in seconds)
        # 5 seconds is reasonable for local HTTP calls
        self.request_timeout: float = float(os.getenv("CODE_KANBAN_TIMEOUT", "5.0"))

        # AI-NOTE: Number of retry attempts for failed requests
        self.max_retries: int = int(os.getenv("CODE_KANBAN_MAX_RETRIES", "3"))

        # AI-NOTE: Whether to enable debug logging
        self.debug: bool = os.getenv("CODE_KANBAN_DEBUG", "false").lower() == "true"

    def __repr__(self) -> str:
        return (
            f"Config(api_base_url={self.api_base_url!r}, "
            f"request_timeout={self.request_timeout}, "
            f"max_retries={self.max_retries}, "
            f"debug={self.debug})"
        )


# AI-NOTE: Global config instance - can be imported and used throughout the package
config = Config()


