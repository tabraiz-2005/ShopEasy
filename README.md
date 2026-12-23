# ShopEasy Support Chatbot

A Streamlit chatbot that answers customer questions using only ShopEasy's
policy documents. Customers can ask questions but cannot upload or change anything.

## Files

- `app.py`: chat interface
- `rag.py`: loads and searches the FAISS index
- `llm.py`: calls the Groq API
- `config.py`: settings
- `vector_store/`: `index.faiss` and `chunks.json`, built in Google Colab

## Deploy on Streamlit Community Cloud

1. Create an app from this repository and choose `app.py` as the main file.
2. In Advanced settings, choose Python 3.13 and add this secret:

        GROQ_API_KEY = "your-key-here"

3. Deploy.

## Run locally

Put the same line in `.streamlit/secrets.toml` (never commit this file), then:

    pip install -r requirements.txt
    streamlit run app.py

## Update the documents

Rebuild the index in Colab with the same embedding model, then replace both
files in `vector_store/`. Do not index staff-only documents: `chunks.json`
contains their readable text.
