# 🤖 Claude Secretarial Agent

An intelligent AI secretary powered by Claude Sonnet 4.5, built with LangGraph and FastAPI.

## Features

- 💬 Natural language conversation interface
- 📅 Calendar management (planned)
- 📧 Email drafting assistance (planned)
- 📁 File organization (planned)
- 🔄 Persistent conversation memory
- 🌐 Multi-user web interface

## Tech Stack

- **LLM**: Anthropic Claude Sonnet 4.5
- **Agent Framework**: LangGraph
- **Backend**: FastAPI
- **Frontend**: Streamlit (Phase 1) → React (Phase 2)
- **Testing**: pytest + pytest-asyncio
- **Language**: Python 3.10+

## Project Structure

```
.
├── src/
│   ├── agent/          # LangGraph agent implementation
│   │   ├── __init__.py
│   │   ├── agent.py    # Main agent logic
│   │   ├── tools.py    # Agent tools (calendar, email, etc.)
│   │   └── state.py    # Conversation state management
│   ├── api/            # FastAPI backend
│   │   ├── __init__.py
│   │   ├── main.py     # FastAPI app
│   │   └── routes.py   # API endpoints
│   └── ui/             # Streamlit frontend
│       └── app.py
├── tests/
│   ├── unit/           # Unit tests
│   └── integration/    # Integration tests
├── .env.example        # Example environment variables
├── requirements.txt    # Python dependencies
└── README.md
```

## Quick Start

### Prerequisites

- Python 3.10 or higher
- Anthropic API key ([get one here](https://console.anthropic.com/))

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd play
```

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=term-missing

# Run specific test file
pytest tests/unit/test_agent.py
```

### Running the Application

**Option 1: Streamlit UI (Development)**
```bash
streamlit run src/ui/app.py
```

**Option 2: FastAPI Backend (Production)**
```bash
uvicorn src.api.main:app --reload
```

Then visit:
- Streamlit: http://localhost:8501
- FastAPI docs: http://localhost:8000/docs

## Development Workflow

This project follows Test-Driven Development (TDD):

1. ✅ Write test first (must fail)
2. ✅ Implement minimal code to pass test
3. ✅ Refactor and verify tests still pass
4. ✅ Maintain ≥80% code coverage

## Configuration

Required environment variables (see `.env.example`):

- `ANTHROPIC_API_KEY`: Your Anthropic API key
- `LOG_LEVEL`: Logging level (default: INFO)
- `MAX_TOKENS`: Max tokens per response (default: 4096)

## Deployment

See deployment documentation for:
- Docker containerization
- Google Cloud Run deployment
- Azure Container Apps deployment
- Environment-specific configurations

## License

MIT

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Write tests for your changes
4. Implement your changes
5. Ensure tests pass and coverage ≥80%
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

## Support

For issues and questions, please open a GitHub issue.
