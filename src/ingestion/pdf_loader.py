


from pathlib import Path

import logging
import uuid

import fitz

from src.ingestion.base_loader import BaseLoader
from src.models.document import Document


logger = logging.getLogger(__name__)


class PDFLoader(BaseLoader):

    def load(
        self,
        file_path: Path
    ) -> Document:

        logger.info(
            f"Loading PDF: {file_path.name}"
        )

        text_parts = []

        pdf = fitz.open(file_path)

        try:

            for page in pdf:

                text_parts.append(
                    page.get_text()
                )

        finally:

            pdf.close()

        content = "\n".join(
            text_parts
        )

        document = Document(
            document_id=str(uuid.uuid4()),
            source_file=file_path.name,
            file_type="pdf",
            content=content,
            metadata={
                "page_count":
                    len(text_parts)
            }
        )

        logger.info(
            f"PDF loaded successfully: "
            f"{file_path.name}"
        )

        return document