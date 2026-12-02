


"""
dense_index.py

FAISS vector index.
"""

import faiss
import pickle
import logging

import numpy as np

from config.paths import VECTOR_DIR


logger = logging.getLogger(__name__)


class DenseIndex:

    def __init__(self):

        self.index = None

        self.chunk_mapping = {}

    def build_index(
        self,
        embeddings: list[dict]
    ):

        logger.info(
            f"Building FAISS index "
            f"for {len(embeddings)} vectors"
        )

        vectors = np.array(

            [
                record["vector"]

                for record in embeddings
            ],

            dtype="float32"

        )

        dimension = vectors.shape[1]

        faiss.normalize_L2( vectors )

        self.index = faiss.IndexFlatIP(dimension)

        self.index.add( vectors )

        for position, record in enumerate(
            embeddings
        ):

            self.chunk_mapping[
                position
            ] = {

                "chunk_id":
                    record["chunk_id"],

                "document_id":
                    record["document_id"],

                "content":
                    record["content"],

                "heading":
                    record["heading"]

            }

        logger.info(
            f"FAISS index built "
            f"with dimension "
            f"{dimension}"
        )

        logger.info(
            f"Indexed "
            f"{len(self.chunk_mapping)} chunks"
        )

    def save(self):

        VECTOR_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        faiss.write_index(

            self.index,

            str(
                VECTOR_DIR
                / "dense.index"
            )

        )

        with open(

            VECTOR_DIR
            / "chunk_mapping.pkl",

            "wb"

        ) as f:

            pickle.dump(
                self.chunk_mapping,
                f
            )

        logger.info(
            "FAISS index saved"
        )

    def load(self):

        self.index = faiss.read_index(

            str(
                VECTOR_DIR
                / "dense.index"
            )

        )

        with open(

            VECTOR_DIR
            / "chunk_mapping.pkl",

            "rb"

        ) as f:

            self.chunk_mapping = (
                pickle.load(f)
            )

        logger.info(
            "FAISS index loaded"
        )

        logger.info(
            f"Loaded "
            f"{len(self.chunk_mapping)} "
            f"chunk mappings"
        )

    def count(self):

        if self.index is None:

            return 0

        return self.index.ntotal





'''
import faiss
import pickle
import logging

import numpy as np

from pathlib import Path

from config.paths import VECTOR_DIR

logger = logging.getLogger(__name__)




class DenseIndex:

    def __init__(self):

        self.index = None

        self.chunk_mapping = {}
        

    def build_index( self, embeddings: list[dict]    ):

        logger.info( f"Building FAISS index "f"for {len(embeddings)} vectors" )

        vectors = np.array([ record["vector"] for record in embeddings ], dtype="float32")

        dimension = vectors.shape[1]

        self.index = faiss.IndexFlatL2( dimension)

        self.index.add(vectors)

        for position, record in enumerate( embeddings):

            self.chunk_mapping[ position] = record[   "chunk_id"   ]

        logger.info(   f"FAISS index built " f"with dimension " f"{dimension}" )

    def save(self):

        VECTOR_DIR.mkdir(  parents=True, exist_ok=True )

        faiss.write_index( self.index, str(  VECTOR_DIR / "dense.index"  ) )

        with open( VECTOR_DIR / "chunk_mapping.pkl", "wb") as f:

            pickle.dump( self.chunk_mapping, f )

        logger.info( "FAISS index saved" )

    def load(self):

        self.index = faiss.read_index( str( VECTOR_DIR / "dense.index" ))

        with open( VECTOR_DIR / "chunk_mapping.pkl", "rb" ) as f:

            self.chunk_mapping = ( pickle.load(f))

        logger.info( "FAISS index loaded")'''