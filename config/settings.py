"""
settings.py
Global system configuration
"""

from pathlib import Path

# =====================================================
# PROJECT
# =====================================================

PROJECT_NAME = "LocalRAG"

BASE_DIR = Path(__file__).resolve().parent.parent

# =====================================================
# LLM
# =====================================================

LLM_MODEL = "llama3.2:3b"

OLLAMA_URL = "http://localhost:11434"

LLM_TEMPERATURE = 0.1

LLM_MAX_TOKENS = 2048

# =====================================================
# EMBEDDINGS
# =====================================================

EMBEDDING_MODEL = "nomic-embed-text"

EMBED_BATCH_SIZE = 32

# =====================================================
# CHUNKING STRATEGY
# =====================================================

# TOP_LEVEL
# SECTION
# SEMANTIC

CHUNK_LEVEL = "SECTION"

# =====================================================
# CHUNKING PARAMETERS
# =====================================================

SECTION_CHUNK_SIZE = 1500

SEMANTIC_MIN_CHUNK = 300

SEMANTIC_MAX_CHUNK = 800

CHUNK_OVERLAP = 100

MIN_CHUNK_WORDS = 50

# =====================================================
# RETRIEVAL
# =====================================================

TOP_K_DENSE = 20

TOP_K_SPARSE = 20

TOP_K_RERANK = 5

# =====================================================
# OCR
# =====================================================

OCR_TRIGGER_THRESHOLD = 100

# =====================================================
# LATENCY ALERTS
# =====================================================

MAX_QUERY_LATENCY_MS = 5000

MAX_EMBEDDING_LATENCY_MS = 10000

# =====================================================
# LOGGING
# =====================================================

LOG_LEVEL = "INFO"


# =====================================================
# BILINGUAL DOCS
# =====================================================
REMOVE_ARABIC_TEXT = True 