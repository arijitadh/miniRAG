


"""
dense_retriever.py

FAISS semantic retrieval.
"""

import logging

import numpy as np

import ollama

import faiss 

from config.settings import (
    EMBEDDING_MODEL
)


logger = logging.getLogger(__name__)


class DenseRetriever:

    def __init__(
        self,
        dense_index
    ):

        self.dense_index = (
            dense_index
        )

    def search(
        self,
        query: str,
        top_k: int = 5
    ):

        logger.info(
            f"Searching: {query}"
        )

        response = ollama.embed(

            model=
                EMBEDDING_MODEL,

            input=
                query

        )

        query_vector = np.array([  response["embeddings"][0] ], dtype="float32" )

        faiss.normalize_L2(query_vector)

        
        distances, indices = (

            self.dense_index.index.search(

                query_vector,

                top_k

            )

        )

        results = []

        for score, idx in zip(

            distances[0],

            indices[0]

        ):

            if idx == -1:

                continue

            results.append({

                "score":
                    float(score),

                "chunk":
                    self.dense_index
                    .chunk_mapping[idx]

            })

        return results