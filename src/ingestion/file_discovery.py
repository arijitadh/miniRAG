


"""
file_discovery.py

Discovers supported files for ingestion.
"""

from pathlib import Path
from typing import List
import logging

from config.constants import SUPPORTED_EXTENSIONS
from config.latency import measure_latency

logger = logging.getLogger(__name__)


class FileDiscovery:

    def __init__(self, root_directory: str):

        self.root_directory = Path(root_directory)

        if not self.root_directory.exists():

            raise FileNotFoundError(
                f"Directory not found: "
                f"{self.root_directory}"
            )

    @measure_latency("file_discovery")
    def discover_files(self) -> List[Path]:

        discovered_files: List[Path] = []

        files_scanned = 0

        logger.info(
            f"Scanning directory: "
            f"{self.root_directory}"
        )

        for file_path in self.root_directory.rglob("*"):

            files_scanned += 1

            if (
                file_path.is_file()
                and file_path.suffix.lower()
                in SUPPORTED_EXTENSIONS
            ):

                discovered_files.append(file_path)

        logger.info(
            f"Files scanned={files_scanned}, "
            f"supported={len(discovered_files)}"
        )

        return sorted(discovered_files)

