import json

import faiss
import streamlit as st
from sentence_transformers import SentenceTransformer

import config


@st.cache_resource(show_spinner="Loading shop documents...")
def load_store():
    """Load the model, index and chunks once, then reuse them."""
    index = faiss.read_index(str(config.INDEX_PATH))
    chunks = json.loads(config.CHUNKS_PATH.read_text(encoding="utf-8"))
    if index.ntotal != len(chunks):
        raise ValueError("index.faiss and chunks.json do not match. Rebuild both in Colab.")
    model = SentenceTransformer(config.EMBEDDING_MODEL)
    return model, index, chunks


def search(question):
    """Return the most relevant chunks, or an empty list if none are close enough."""
    model, index, chunks = load_store()
    vector = model.encode(
        [question], normalize_embeddings=True, convert_to_numpy=True
    ).astype("float32")
    scores, ids = index.search(vector, config.TOP_K)
    return [
        {**chunks[i], "score": float(score)}
        for score, i in zip(scores[0], ids[0])
        if i != -1 and score >= config.MIN_SCORE
    ]
