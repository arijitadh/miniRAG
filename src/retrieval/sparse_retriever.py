


"""
sparse_retriever.py

BM25 retrieval.
"""

import logging

logger = logging.getLogger(__name__)


class SparseRetriever:

    def __init__(
        self,
        sparse_index
    ):

        self.sparse_index = (
            sparse_index
        )

    def search(
        self,
        query,
        top_k=10
    ):

        query_tokens = (
            query.lower()
            .split()
        )

        scores = (
            self.sparse_index
            .bm25
            .get_scores(
                query_tokens
            )
        )

        ranked = sorted(

            enumerate(scores),

            key=lambda x: x[1],

            reverse=True

        )[:top_k]

        results = []

        for idx, score in ranked:

            results.append({

                "score":
                    float(score),

                "chunk":
                    self.sparse_index
                    .chunk_mapping[idx]

            })

        return results