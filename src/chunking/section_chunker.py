


"""
section_chunker.py

Structure-aware chunking for
banking and regulatory documents.
"""


import re
import uuid
import logging

from config.settings import CHUNK_LEVEL
from config.latency import measure_latency
from config.settings import CHUNK_LEVEL, MIN_CHUNK_WORDS

from src.models.chunk import Chunk
from src.models.document import Document


logger = logging.getLogger(__name__)


class SectionChunker:

    TOP_LEVEL_PATTERN = re.compile(
        r"(?=^\d+[\.\)]?\s+[A-Z])",
        re.MULTILINE
    )

    SECTION_PATTERN = re.compile(
        r"(?=^\d+(?:\.\d+)+\s+)",
        re.MULTILINE
    )

    @measure_latency("section_chunking")
    def chunk_document(
        self,
        document: Document
    ) -> list[Chunk]:

        logger.info(
            f"Chunking document: "
            f"{document.source_file}"
        )

        content = document.content

        # -----------------------------
        # Select Chunking Strategy
        # -----------------------------

        if CHUNK_LEVEL == "TOP_LEVEL":

            sections = (
                self.TOP_LEVEL_PATTERN
                .split(content)
            )

        elif CHUNK_LEVEL == "SECTION":

            sections = (
                self.SECTION_PATTERN
                .split(content)
            )

        else:

            raise ValueError(
                f"Unsupported chunk level: "
                f"{CHUNK_LEVEL}"
            )

        sections = [

            section.strip()

            for section in sections

            if section.strip()

        ]

        # ----------------------------------
        # Merge tiny chunks
        # ----------------------------------

        merged_sections = []

        buffer = ""

        for section in sections:

            word_count = len(
                section.split()
            )

            if word_count < MIN_CHUNK_WORDS:

                buffer += "\n\n" + section

            else:

                if buffer:

                    section = (
                        buffer
                        + "\n\n"
                        + section
                    )

                    buffer = ""

                merged_sections.append(
                    section
                )

        if buffer:

            if merged_sections:

                merged_sections[-1] += (
                    "\n\n"
                    + buffer
                )

            else:

                merged_sections.append(
                    buffer
                )

                sections = merged_sections

        chunks = []

        for index, section_text in enumerate(
            sections,
            start=1
        ):

            lines = (
                section_text
                .splitlines()
            )

            heading = (
                lines[0].strip()
                if lines
                else "UNKNOWN"
            )

            chunk = Chunk(

                chunk_id=str(
                    uuid.uuid4()
                ),

                document_id=
                    document.document_id,

                section_id=
                    f"SEC_{index:04d}",

                content=
                    section_text,

                metadata={

                    "chunk_number":
                        index,

                    "heading":
                        heading,

                    "source_file":
                        document.source_file,

                    "chunk_level":
                        CHUNK_LEVEL

                }

            )

            chunks.append(
                chunk
            )

        logger.info(
            f"Created "
            f"{len(chunks)} chunks "
            f"from "
            f"{document.source_file}"
        )

        return chunks
    

'''
import re
import uuid
import logging

from config.settings import CHUNK_LEVEL
from config.latency import measure_latency

from src.models.chunk import Chunk
from src.models.document import Document


logger = logging.getLogger(__name__)


class SectionChunker:

    TOP_LEVEL_PATTERN = re.compile(
        r"(?=^\d+[\.\)]?\s+[A-Z])",
        re.MULTILINE
    )

    SECTION_PATTERN = re.compile(
        r"(?=^\d+(?:\.\d+)+\s+)",
        re.MULTILINE
    )

    @measure_latency("section_chunking")
    def chunk_document(
        self,
        document: Document
    ) -> list[Chunk]:

        logger.info(
            f"Chunking document: "
            f"{document.source_file}"
        )

        content = document.content

        # -----------------------------
        # Select Chunking Strategy
        # -----------------------------

        if CHUNK_LEVEL == "TOP_LEVEL":

            sections = (
                self.TOP_LEVEL_PATTERN
                .split(content)
            )

        elif CHUNK_LEVEL == "SECTION":

            sections = (
                self.SECTION_PATTERN
                .split(content)
            )

        else:

            raise ValueError(
                f"Unsupported chunk level: "
                f"{CHUNK_LEVEL}"
            )

        sections = [

            section.strip()

            for section in sections

            if section.strip()

        ]

        chunks = []

        for index, section_text in enumerate(
            sections,
            start=1
        ):

            lines = (
                section_text
                .splitlines()
            )

            heading = (
                lines[0].strip()
                if lines
                else "UNKNOWN"
            )

            chunk = Chunk(

                chunk_id=str(
                    uuid.uuid4()
                ),

                document_id=
                    document.document_id,

                section_id=
                    f"SEC_{index:04d}",

                content=
                    section_text,

                metadata={

                    "chunk_number":
                        index,

                    "heading":
                        heading,

                    "source_file":
                        document.source_file,

                    "chunk_level":
                        CHUNK_LEVEL

                }

            )

            chunks.append(
                chunk
            )

        logger.info(
            f"Created "
            f"{len(chunks)} chunks "
            f"from "
            f"{document.source_file}"
        )

        return chunks
    
'''