from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Files created in Colab
INDEX_PATH = BASE_DIR / "vector_store" / "index.faiss"
CHUNKS_PATH = BASE_DIR / "vector_store" / "chunks.json"

# Search (must be the same embedding model that built the index)
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
TOP_K = 4
MIN_SCORE = 0.30  # raise it if off-topic questions get answers, lower it if real ones don't

# Groq
GROQ_MODEL = "openai/gpt-oss-120b"
MAX_OUTPUT_TOKENS = 1500

# Limits that protect your Groq quota
MAX_QUESTION_CHARS = 500
MAX_QUESTIONS_PER_SESSION = 20

# Text shown to customers
SHOP_NAME = "ShopEasy"
NOT_FOUND_MESSAGE = "I couldn't find this in the shop's documents"
