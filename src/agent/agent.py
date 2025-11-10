"""
Secretarial Agent powered by Claude Sonnet 4.5.

This module implements a conversational AI secretary using Anthropic's Claude API
with LangGraph for state management.
"""
from typing import Optional

from anthropic import Anthropic


class SecretarialAgent:
    """
    AI Secretary agent using Claude Sonnet 4.5.

    Maintains conversation history and provides secretarial assistance
    through natural language interaction.

    Attributes:
        api_key: Anthropic API key
        client: Anthropic API client
        conversation_history: List of conversation messages
        model: Claude model identifier
        max_tokens: Maximum tokens per response
    """

    DEFAULT_MODEL = "claude-sonnet-4-5-20250929"
    DEFAULT_MAX_TOKENS = 4096

    def __init__(
        self,
        api_key: Optional[str] = None,
        model: Optional[str] = None,
        max_tokens: Optional[int] = None,
    ):
        """
        Initialize the Secretarial Agent.

        Args:
            api_key: Anthropic API key (required)
            model: Claude model to use (defaults to Sonnet 4.5)
            max_tokens: Maximum tokens per response

        Raises:
            ValueError: If API key is not provided
        """
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY is required")

        self.api_key = api_key
        self.model = model or self.DEFAULT_MODEL
        self.max_tokens = max_tokens or self.DEFAULT_MAX_TOKENS
        self.conversation_history: list[dict] = []

        # Initialize Anthropic client
        self.client = Anthropic(api_key=api_key)

    def run(self, user_message: str) -> str:
        """
        Process a user message and return agent response.

        Args:
            user_message: User's input message

        Returns:
            Agent's response text
        """
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })

        # Call Claude API
        response = self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            messages=self.conversation_history,
        )

        # Extract response text
        response_text = response.content[0].text

        # Add assistant response to history
        self.conversation_history.append({
            "role": "assistant",
            "content": response_text
        })

        return response_text
