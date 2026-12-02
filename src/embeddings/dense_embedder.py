


"""
dense_embedder.py

Dense embedding generation
using Ollama embeddings.
"""

import logging

import ollama

from config.settings import (EMBEDDING_MODEL, EMBED_BATCH_SIZE)

from config.latency import (measure_latency)

from src.models.chunk import Chunk


logger = logging.getLogger(__name__)


class DenseEmbedder:

    def __init__(self):

        self.model = EMBEDDING_MODEL

        self.batch_size = EMBED_BATCH_SIZE

    @measure_latency("dense_embedding")
    def embed_chunks(self, chunks: list[Chunk]) -> list[dict]:

        logger.info(f"Embedding " f"{len(chunks)} chunks " f"using {self.model}" )

        embeddings = []

        for start in range( 0, len(chunks), self.batch_size ):

            batch = chunks[ start: start + self.batch_size ]

            texts = [chunk.content

                for chunk in batch

            ]

            response = ollama.embed( model=self.model, input=texts )

            vectors = ( response["embeddings"])

            for chunk, vector in zip( batch, vectors):

                embeddings.append({

                    "chunk_id": chunk.chunk_id,

                    "document_id": chunk.document_id,

                    "content": chunk.content,

                    "heading": chunk.metadata.get('heading', 'UNKNOWN'),

                    "vector": vector

                })

        logger.info( f"Generated " f"{len(embeddings)} embeddings"       )

        return embeddings