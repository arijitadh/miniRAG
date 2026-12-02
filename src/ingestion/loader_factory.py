


"""
loader_factory.py
"""

from pathlib import Path

from src.ingestion.pdf_loader import PDFLoader
from src.ingestion.docx_loader import DOCXLoader
from src.ingestion.xlsx_loader import XLSXLoader
from src.ingestion.html_loader import HTMLLoader
from src.ingestion.txt_loader import TXTLoader


class LoaderFactory:

    def get_loader(
        self,
        file_path: Path
    ):

        extension = (
            file_path.suffix.lower()
        )

        if extension == ".pdf":
            return PDFLoader()

        if extension == ".docx":
            return DOCXLoader()

        if extension == ".xlsx":
            return XLSXLoader()

        if extension in {
            ".html",
            ".htm"
        }:
            return HTMLLoader()

        if extension == ".txt":
            return TXTLoader()

        raise ValueError(
            f"No loader found for "
            f"{extension}"
        )