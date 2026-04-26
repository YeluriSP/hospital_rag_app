from sentence_transformers import SentenceTransformer

# load once globally
model = SentenceTransformer("all-MiniLM-L6-v2")

def embed(texts):
    return model.encode(texts).tolist()