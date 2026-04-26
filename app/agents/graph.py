from langgraph.graph import StateGraph
from app.db.chroma import retrieve, store_document
from app.utils.llm import call_llm
from app.rag.pipeline import rag_pipeline
from app.db.chroma import store_document

# -------------------------
# STATE (shared memory)
# -------------------------
# We use dict as state:
# {
#   "query": str,
#   "role": str,
#   "doc": str (optional),
#   "answer": str
# }


# -------------------------
# ROUTER (decision maker)
# -------------------------
def router(state):
    query = state["query"].lower()

    if "store" in query:
        return "store"
    elif "csv" in query or "data" in query:
        return "sql"
    else:
        return "rag"


# -------------------------
# NODES
# -------------------------

def rag_node(state):
    filters = state.get("filters", None)

    docs = retrieve(
        state["query"],
        state["role"],
        filters=filters
    )

    context = "\n\n".join(docs) if docs else "No relevant context found."

    prompt = f"""
Use ONLY the context below.

Context:
{context}

Question:
{state['query']}
"""

    answer = call_llm([{"role": "user", "content": prompt}])

    return {"answer": answer}


def store_node(state):
    if "doc" not in state:
        return {"answer": "No document provided."}

    metadata = state.get("metadata", {})

    store_document(
        state["doc"],
        state["role"],
        metadata=metadata
    )

    return {"answer": "Document stored successfully."}


# simple placeholder SQL node
def sql_node(state):
    return {
        "answer": "SQL functionality not fully implemented yet."
    }


# -------------------------
# BUILD GRAPH
# -------------------------

builder = StateGraph(dict)

# nodes
builder.add_node("router", lambda state: state)  # required
builder.add_node("rag", rag_node)
builder.add_node("store", store_node)
builder.add_node("sql", sql_node)

# entry
builder.set_entry_point("router")

# conditional routing
builder.add_conditional_edges(
    "router",
    router,
    {
        "rag": "rag",
        "store": "store",
        "sql": "sql"
    }
)

# compile
graph = builder.compile()