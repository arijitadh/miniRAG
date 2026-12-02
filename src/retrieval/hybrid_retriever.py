


"""
hybrid_retriever.py using Reciprocal Rank Fusion (RRF)

Dense + BM25 retrieval.
"""

import logging

logger = logging.getLogger(__name__)


class HybridRetriever:

    def __init__(
        self,
        dense_retriever,
        sparse_retriever
    ):

        self.dense = (
            dense_retriever
        )

        self.sparse = (
            sparse_retriever
        )

    def search(
        self,
        query,
        top_k=10,
        rrf_k=60
    ):

        dense_results = (
            self.dense.search(
                query,
                top_k=top_k
            )
        )

        sparse_results = (
            self.sparse.search(
                query,
                top_k=top_k
            )
        )

        scores = {}

        # Dense ranks

        for rank, result in enumerate(
            dense_results,
            start=1
        ):

            chunk_id = (
                result["chunk"]
                ["chunk_id"]
            )

            scores.setdefault(
                chunk_id,
                {
                    "score": 0,
                    "chunk":
                        result["chunk"]
                }
            )

            scores[
                chunk_id
            ]["score"] += (

                1 /
                (
                    rrf_k +
                    rank
                )

            )

        # Sparse ranks

        for rank, result in enumerate(
            sparse_results,
            start=1
        ):

            chunk_id = (
                result["chunk"]
                ["chunk_id"]
            )

            scores.setdefault(
                chunk_id,
                {
                    "score": 0,
                    "chunk":
                        result["chunk"]
                }
            )

            scores[
                chunk_id
            ]["score"] += (

                1 /
                (
                    rrf_k +
                    rank
                )

            )

        final_results = sorted(

            scores.values(),

            key=lambda x:
                x["score"],

            reverse=True

        )

        return final_results[
            :top_k
        ]