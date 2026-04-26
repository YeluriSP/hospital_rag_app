from app.db.chroma import collection
from app.rag.embeddings import embed


def retrieve_documents(query: str, user_role: str, n_results: int = 10):
    query_embedding = embed([query])[0]

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )

    docs = results.get("documents", [[]])[0]
    metas = results.get("metadatas", [[]])[0]

    # Role-based filtering
    filtered_docs = [
        doc for doc, meta in zip(docs, metas)
        if user_role in meta.get("access", [])
    ]

    return filtered_docs[:5]

def format_context(docs: list):
    if not docs:
        return "No relevant medical context found."

    context = "\n\n".join(docs)
    return context