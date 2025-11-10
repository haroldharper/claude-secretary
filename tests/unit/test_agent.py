"""
Unit tests for the LangGraph agent.

Following TDD protocol: These tests are written BEFORE implementation.
"""
import pytest
from unittest.mock import MagicMock


class TestAgentInitialization:
    """Tests for agent initialization and configuration."""

    @pytest.mark.unit
    def test_agent_requires_api_key(self):
        """Agent should raise error if API key is missing."""
        # This test will fail until we implement the agent
        # Expected behavior: Agent initialization without API key should raise ValueError
        from src.agent.agent import SecretarialAgent

        with pytest.raises(ValueError, match="ANTHROPIC_API_KEY"):
            SecretarialAgent(api_key=None)

    @pytest.mark.unit
    def test_agent_initializes_with_valid_key(self):
        """Agent should initialize successfully with valid API key."""
        from src.agent.agent import SecretarialAgent

        agent = SecretarialAgent(api_key="sk-ant-test-key")
        assert agent is not None
        assert agent.api_key == "sk-ant-test-key"


class TestAgentBasicInteraction:
    """Tests for basic agent conversation capabilities."""

    @pytest.mark.unit
    def test_agent_responds_to_greeting(self, mock_anthropic_client):
        """Agent should respond appropriately to greetings."""
        from src.agent.agent import SecretarialAgent

        agent = SecretarialAgent(api_key="sk-ant-test-key")
        agent.client = mock_anthropic_client

        response = agent.run("Hello")

        assert response is not None
        assert isinstance(response, str)
        assert len(response) > 0
        mock_anthropic_client.messages.create.assert_called_once()

    @pytest.mark.unit
    def test_agent_maintains_conversation_context(self, mock_anthropic_client):
        """Agent should maintain conversation history across multiple turns."""
        from src.agent.agent import SecretarialAgent

        agent = SecretarialAgent(api_key="sk-ant-test-key")
        agent.client = mock_anthropic_client

        # First turn
        agent.run("My name is Harold")

        # Second turn
        agent.run("What's my name?")

        # Should have been called twice (once per turn)
        assert mock_anthropic_client.messages.create.call_count == 2

        # Should have conversation history
        assert len(agent.conversation_history) >= 4  # 2 user + 2 assistant messages


class TestAgentConfiguration:
    """Tests for agent configuration and model parameters."""

    @pytest.mark.unit
    def test_agent_uses_correct_model(self, mock_anthropic_client):
        """Agent should use Claude Sonnet 4.5 by default."""
        from src.agent.agent import SecretarialAgent

        agent = SecretarialAgent(api_key="sk-ant-test-key")
        agent.client = mock_anthropic_client

        agent.run("Hello")

        call_args = mock_anthropic_client.messages.create.call_args
        assert call_args.kwargs["model"] == "claude-sonnet-4-5-20250929"

    @pytest.mark.unit
    def test_agent_respects_max_tokens_setting(self, mock_anthropic_client):
        """Agent should respect max_tokens configuration."""
        from src.agent.agent import SecretarialAgent

        agent = SecretarialAgent(api_key="sk-ant-test-key", max_tokens=1000)
        agent.client = mock_anthropic_client

        agent.run("Hello")

        call_args = mock_anthropic_client.messages.create.call_args
        assert call_args.kwargs["max_tokens"] == 1000
