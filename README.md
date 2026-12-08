# RAGFence
(Retrieval-Augmented)

RAGFence is a local-first cybersecurity capstone prototype. It checks whether a small RAG-style demo app keeps synthetic documents separated between two tenants.

The project contains:
- A FastAPI demo app with two fake users and two synthetic documents.
- A command-line scanner that checks whether each user receives only their own document.
- Pytest tests for the app’s behavior and the scanner’s local-target restriction.
- A GitHub Actions workflow configured to run the tests on pushes and pull requests.

> **Status:** Educational prototype, not production security software. It uses no AI model, embeddings, or vector database. The documents are stored in memory.

## Problem and goal

A RAG application retrieves information from documents in response to a user’s query. If tenant access controls are incorrect, a user might receive another tenant’s data.

RAGFence demonstrates a narrow check for that risk:
- Alice belongs to `tenant-a` and should receive `alpha-note`.
- Bob belongs to `tenant-b` and should receive `beta-note`.
- Neither user should receive the other tenant’s document.

The scanner checks those expected and forbidden document IDs and reports whether the checks pass.

## Important limitations

- The demo uses an `X-User` header to choose Alice or Bob. This is only a test fixture—not real authentication. A client can choose its own header, so this design must not be used in production.
- The scanner allows only HTTP URLs using `localhost` or `127.0.0.1`. It is meant for this local demo.
- Passing the tests only shows that the specific tested behaviors passed. It does not prove the app or a real AI system is secure.
- Do not remove the local-target restriction or test systems without authorization.

## Project structure

```text
project1/
├── .github/
│   └── workflows/
│       └── tests.yml
├── demo\_app/
│   ├── __init__.py
│   └── app.py
├── ragfence/
│   ├── __init__.py
│   └── cli.py
├── tests/
│   ├── test\_app.py
│   └── test\_scanner.py
├── .gitignore
├── pytest.ini
├── README.md
└── requirements.txt
