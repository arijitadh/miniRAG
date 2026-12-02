


"""
bert_reranker.py

BGE Cross Encoder Reranker
"""

import logging

from tqdm import tqdm

from sentence_transformers import (
    CrossEncoder
)

logger = logging.getLogger(__name__)


class BERTReranker:

    def __init__(self):

        logger.info(
            "Loading BGE reranker..."
        )

        self.model = CrossEncoder(
            "BAAI/bge-reranker-base"
        )

        logger.info(
            "BGE reranker loaded"
        )

    def rerank(
        self,
        query: str,
        results: list[dict],
        top_k: int = 5
    ) -> list[dict]:

        if not results:

            return []

        pairs = []

        for result in results:

            pairs.append(
                [
                    query,
                    result["chunk"]["content"]
                ]
            )

        logger.info(
            f"Reranking "
            f"{len(pairs)} chunks"
        )

        scores = []

        for pair in tqdm(
            pairs,
            desc="Reranking",
            unit="chunk"
        ):

            score = self.model.predict(
                [pair]
            )[0]

            scores.append(
                float(score)
            )

        reranked = []

        for result, score in zip(
            results,
            scores
        ):

            reranked.append({

                "score":
                    score,

                "chunk":
                    result["chunk"]

            })

        reranked.sort(

            key=lambda x:
                x["score"],

            reverse=True

        )

        return reranked[:top_k]