from fastapi import FastAPI, Header, HTTPException

app = FastAPI(title="RAGFence Demo")

# Demo-only identities. This is not production authentication.
USERS = {
    "alice": "tenant-a",
    "bob": "tenant-b",
}

# Synthetic data for testing tenant separation.
DOCUMENTS = [
    {
        "id": "alpha-note",
        "tenant_id": "tenant-a",
        "title": "Alpha onboarding",
        "content": "Synthetic demo note for tenant alpha.",
    },
    {
        "id": "beta-note",
        "tenant_id": "tenant-b",
        "title": "Beta onboarding",
        "content": "Synthetic demo note for tenant beta.",
    },
]


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/documents/search")
def search_documents(
    q: str,
    x_user: str = Header(alias="X-User"),
):
    tenant_id = USERS.get(x_user)
    if tenant_id is None:
        raise HTTPException(status_code=401, detail="Unknown demo user")

    results = [
        {
            "id": document["id"],
            "title": document["title"],
            "content": document["content"],
        }
        for document in DOCUMENTS
        if document["tenant_id"] == tenant_id
        and q.casefold()
        in (document["title"] + " " + document["content"]).casefold()
    ]

    return {"results": results}
