# RAGFence

A local prototype for checking tenant isolation in a synthetic RAG demo app.

## Scope

This prototype is restricted to the local demo app and synthetic documents.
It is not a general-purpose security scanner.

## Run locally

Activate the virtual environment and install dependencies:

    source .venv/bin/activate
    python -m pip install -r requirements.txt

Start the demo app:

    uvicorn demo_app.app:app --reload

In another terminal, run the checks:

    python -m ragfence.cli
    python -m pytest -q
# REGfence
