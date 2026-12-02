


"""
sparse_index.py

BM25 index.
"""

import pickle
import logging
import re 

from rank_bm25 import BM25Okapi

from config.paths import BM25_DIR


logger = logging.getLogger(__name__)


class SparseIndex:

    def __init__(self):

        self.bm25 = None

        self.chunk_mapping = {}

    def build_index(
        self,
        chunks
    ):

        corpus = []

        for idx, chunk in enumerate(chunks):

            text = chunk.content

            tokens = re.findall(r" \b\w+\b", text.lower())
                  
    
            corpus.append(
                tokens
            )

            self.chunk_mapping[idx] = {

                "chunk_id":
                    chunk.chunk_id,

                "document_id":
                    chunk.document_id,

                "heading":
                    chunk.metadata.get(
                        "heading",
                        "UNKNOWN"
                    ),

                "content":
                    chunk.content

            }

        self.bm25 = BM25Okapi(
            corpus
        )

        logger.info(
            f"BM25 indexed "
            f"{len(corpus)} chunks"
        )

    def save(self):

        BM25_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(
            BM25_DIR / "bm25.pkl",
            "wb"
        ) as f:

            pickle.dump(
                self.bm25,
                f
            )

        with open(
            BM25_DIR /
            "chunk_mapping.pkl",
            "wb"
        ) as f:

            pickle.dump(
                self.chunk_mapping,
                f
            )

    def load(self):

        with open(
            BM25_DIR / "bm25.pkl",
            "rb"
        ) as f:

            self.bm25 = (
                pickle.load(f)
            )

        with open(
            BM25_DIR /
            "chunk_mapping.pkl",
            "rb"
        ) as f:

            self.chunk_mapping = (
                pickle.load(f)
            )