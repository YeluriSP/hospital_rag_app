import streamlit as st
import os

from app.auth.firebase_auth import get_user_role
from app.agents.graph import graph
from app.utils.file_loader import load_file

st.set_page_config(page_title="Medical AI Assistant")

st.title("Medical AI Assistant")

# -----------------------
# USER / ROLE
# -----------------------
email = st.text_input("Enter your email")
role = get_user_role(email) if email else "user"

st.write(f"Role: **{role}**")

# -----------------------
# DOCUMENT STORAGE
# -----------------------
st.subheader("Store Document")

# File upload
uploaded_file = st.file_uploader(
    "Upload medical file",
    type=["pdf", "txt", "docx", "csv"]
)

# Text fallback
doc_input = st.text_area("Or paste medical document")

# Optional metadata (useful for filters)
st.markdown("### Optional Metadata (for better retrieval)")
disease = st.text_input("Disease (e.g., diabetes)")
doc_type = st.selectbox(
    "Document Type",
    ["", "symptoms", "treatment", "report", "general"]
)

if st.button("Store Document"):

    text = None

    # -------- FILE PATH --------
    if uploaded_file:
        file_name = uploaded_file.name
        temp_path = f"temp_{file_name}"

        with open(temp_path, "wb") as f:
            f.write(uploaded_file.read())

        text = load_file(temp_path)
        os.remove(temp_path)  # cleanup

    # -------- TEXT PATH --------
    elif doc_input.strip():
        text = doc_input

    else:
        st.error("Please upload a file or enter text")
        st.stop()

    # -------- METADATA --------
    metadata = {}

    if disease:
        metadata["disease"] = disease.lower()

    if doc_type:
        metadata["type"] = doc_type.lower()

    # -------- STORE --------
    with st.spinner("Storing document..."):
        result = graph.invoke({
            "query": "store this document",
            "role": role,
            "doc": text,
            "metadata": metadata   # pass metadata
        })

    st.success(result["answer"])


# -----------------------
# QUERY SECTION
# -----------------------
st.subheader("Ask Question")

query = st.text_input("Enter your question")

# Optional filter at query time
st.markdown("### Optional Filters")
filter_disease = st.text_input("Filter by disease")
filter_type = st.selectbox(
    "Filter by type",
    ["", "symptoms", "treatment", "report", "general"]
)

if st.button("Submit Query"):

    filters = {}

    if filter_disease:
        filters["disease"] = filter_disease.lower()

    if filter_type:
        filters["type"] = filter_type.lower()

    with st.spinner("Thinking..."):
        result = graph.invoke({
            "query": query,
            "role": role,
            "filters": filters   # pass filters
        })

    st.write("### Answer")
    st.write(result["answer"])