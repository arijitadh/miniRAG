
"""
paths.py
# create path objects for paths.py and pathlib variables for folders that act as storage buckets for files generated, modified, 
# or read while your app is running (for example, logs, storage, vectors, BM25 indexes, metadata, chats)
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = ROOT / "data"

RAW_DIR = DATA_DIR / "raw"

PROCESSED_DIR = DATA_DIR / "processed"

CHUNK_DIR = DATA_DIR / "chunks"

VECTOR_DIR = ROOT / "storage" / "faiss"

BM25_DIR = ROOT / "storage" / "bm25"

LOG_DIR = ROOT / "logs"

TRACE_DIR = ROOT / "traces"

DB_DIR = ROOT / "storage"

METADATA_DB = DB_DIR / "metadata.db"

CHAT_DB = DB_DIR / "chat_history.db"

for path in [
    RAW_DIR,
    PROCESSED_DIR,
    CHUNK_DIR,
    VECTOR_DIR,
    BM25_DIR,
    LOG_DIR,
    TRACE_DIR,
    DB_DIR
]:
    path.mkdir(parents=True, exist_ok=True)