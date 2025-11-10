#!/bin/bash
# Start FastAPI server for AI Secretary

source venv/bin/activate
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
