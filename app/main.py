from app.agents.graph import graph

# -------- TEST 1: STORE FIRST --------
result = graph.invoke({
    "query": "store this document",
    "role": "doctor",
    "doc": """
    Diabetes is a chronic disease where the body cannot regulate blood sugar properly.
    Symptoms include fatigue, frequent urination, and increased thirst.
    """
})

print("\nSTORE Response:\n", result["answer"])


# -------- TEST 2: RAG --------
result = graph.invoke({
    "query": "What are symptoms of diabetes?",
    "role": "doctor"
})

print("\nRAG Response:\n", result["answer"])


# -------- TEST 3: SQL --------
result = graph.invoke({
    "query": "analyze csv data",
    "role": "doctor"
})

print("\nSQL Response:\n", result["answer"])