from app.rag.retriever import retrieve_documents, format_context
from app.utils.llm import call_llm


def rag_pipeline(query: str, user_role: str):
    # Step 1: Retrieve
    docs = retrieve_documents(query, user_role)

    # Step 2: Format
    context = format_context(docs)

    # Step 3: Prompt
    prompt = f"""
You are a medical assistant AI.

Use ONLY the provided context to answer.
If the answer is not in the context, say "I don't know."

Context:
{context}

Question:
{query}
"""

    # Step 4: Call LLM
    answer = call_llm([
        {"role": "user", "content": prompt}
    ])

    return answer