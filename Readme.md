# Medical AI Assistant (RAG + LangGraph + Firebase Auth)

A **role-based GenAI system** that enables secure medical document storage and intelligent querying using **Retrieval-Augmented Generation (RAG)**.

---

## Features

* Authentication (Firebase)

  * Role-based access: `doctor`, `board`, `user`

* Document Ingestion

  * Supports: PDF, TXT, DOCX, CSV
  * Automatic chunking + embeddings

* RAG Pipeline

  * ChromaDB for vector storage
  * Semantic search with metadata filtering

* Agentic Workflow (LangGraph)

  * Dynamic routing:

    * RAG (question answering)
    * Document storage
    * SQL-like queries (basic)

* Access Control

  * Documents filtered based on user role

* Streamlit UI

  * Upload documents
  * Ask medical questions
  * Apply filters (disease, type)

* Dockerized

  * Fully containerized for reproducibility

---

## Architecture

```
User → Streamlit UI → LangGraph Agent
                         ↓
        ┌───────────────┼───────────────┐
        ↓               ↓               ↓
      RAG           Store Docs         SQL
        ↓               ↓
   ChromaDB        Chunk + Embed
        ↓
     DeepSeek LLM
```

---

## Project Structure

```
app/
├── agents/        # LangGraph workflows
├── auth/          # Firebase authentication
├── db/            # ChromaDB setup
├── rag/           # chunking, embeddings, retrieval
├── ui/            # Streamlit UI
├── utils/         # LLM + file loader
```

---

## Setup (Local)

### 1. Clone repo

```bash
git clone <your-repo-url>
cd medical-ai-assistant
```

### 2. Create environment

```bash
python -m venv app_env
app_env\Scripts\activate   # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add environment variables

Create `.env` file:

```
DEEPSEEK_API_KEY=your_api_key_here
```

---

### 5. Run app

```bash
streamlit run app/ui/ui_app.py
```

---

## Docker Setup

### Build image

```bash
docker build -t medical-ai .
```

### Run container

```bash
docker run -p 8501:8501 --env-file .env medical-ai
```

### With persistent DB

```bash
docker run -p 8501:8501 \
  --env-file .env \
  -v ${PWD}/chroma_db:/app/chroma_db \
  medical-ai
```

---

## Example Usage

### Store document

* Upload a PDF or paste medical text
* Add metadata (e.g., disease = diabetes)

### Query

```
What are symptoms of diabetes?
```

### Apply filters

* disease: diabetes
* type: treatment

---

## Key Concepts

* Retrieval-Augmented Generation (RAG)
* Vector databases (ChromaDB)
* Embeddings (Sentence Transformers)
* Agent-based workflows (LangGraph)
* Role-based access control

---

## Author

Sai Prasanth
