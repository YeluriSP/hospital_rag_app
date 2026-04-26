import chromadb
from chromadb.config import Settings

from app.rag.chunking import chunk_text
from app.rag.embeddings import embed

import uuid

# -------------------------
# DB INIT (persistent)
# -------------------------
from chromadb import PersistentClient
client = PersistentClient(path="chroma_db")

collection = client.get_or_create_collection(
    name="medical_docs"
)

# -------------------------
# STORE DOCUMENTS
# -------------------------
def store_document(doc: str, role_access: str, metadata: dict = None):
    chunks = chunk_text(doc)
    embeddings = embed(chunks)

    for i, chunk in enumerate(chunks):
        # default metadata
        base_metadata = {
            "access": [role_access]
        }

        # merge extra metadata if provided
        if metadata:
            base_metadata.update(metadata)

        collection.add(
            ids=[f"{role_access}_{uuid.uuid4()}"],
            documents=[chunk],
            embeddings=[embeddings[i]],
            metadatas=[base_metadata]
        )

    print("Document stored successfully")

# -------------------------
# RETRIEVE DOCUMENTS
# -------------------------
def retrieve(query: str, user_role: str, filters: dict = None):
    query_embedding = embed([query])[0]

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=10
    )

    docs = results.get("documents", [[]])[0]
    metas = results.get("metadatas", [[]])[0]

    filtered_docs = []

    for doc, meta in zip(docs, metas):
        # role filtering
        if user_role not in meta.get("access", []):
            continue

        # optional metadata filtering
        if filters:
            match = True
            for key, value in filters.items():
                if meta.get(key) != value:
                    match = False
                    break
            if not match:
                continue

        filtered_docs.append(doc)

    return filtered_docs[:5]