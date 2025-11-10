"""
Pytest configuration and shared fixtures.
"""
import os
from typing import Generator
from unittest.mock import AsyncMock, MagicMock

import pytest
from anthropic import Anthropic


@pytest.fixture
def mock_anthropic_client() -> Generator[MagicMock, None, None]:
    """
    Mock Anthropic client for testing without API calls.

    Returns:
        Mock client with pre-configured responses
    """
    client = MagicMock(spec=Anthropic)

    # Mock messages.create response
    mock_message = MagicMock()
    mock_message.content = [MagicMock(text="Hello! I'm your AI secretary.")]
    mock_message.stop_reason = "end_turn"
    mock_message.model = "claude-sonnet-4-5-20250929"

    client.messages.create.return_value = mock_message

    yield client


@pytest.fixture
async def mock_async_anthropic_client() -> Generator[AsyncMock, None, None]:
    """
    Mock async Anthropic client for testing async workflows.

    Returns:
        Async mock client
    """
    client = AsyncMock(spec=Anthropic)

    # Mock async messages.create response
    mock_message = MagicMock()
    mock_message.content = [MagicMock(text="Hello! I'm your AI secretary.")]
    mock_message.stop_reason = "end_turn"
    mock_message.model = "claude-sonnet-4-5-20250929"

    client.messages.create.return_value = mock_message

    yield client


@pytest.fixture
def api_key() -> str:
    """
    Get Anthropic API key from environment.
    Skip tests requiring API key if not available.

    Returns:
        API key string
    """
    key = os.getenv("ANTHROPIC_API_KEY")
    if not key:
        pytest.skip("ANTHROPIC_API_KEY not set")
    return key


@pytest.fixture
def sample_conversation_history() -> list[dict]:
    """
    Sample conversation history for testing state management.

    Returns:
        List of message dictionaries
    """
    return [
        {"role": "user", "content": "Hello"},
        {"role": "assistant", "content": "Hi! How can I help you today?"},
        {"role": "user", "content": "Schedule a meeting for tomorrow at 2pm"},
    ]
