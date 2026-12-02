
"""
fingerprint.py

Generates file fingerprints and metadata.
"""


from pathlib import Path

from datetime import datetime

import hashlib

import logging

from config.latency import measure_latency


logger = logging.getLogger(__name__)


class FingerprintGenerator:

    def generate_hash(
        self,
        file_path: Path
    ) -> str:

        md5 = hashlib.md5()

        with open(file_path, "rb") as file:

            while chunk := file.read(8192):

                md5.update(chunk)

        fingerprint = md5.hexdigest()

        logger.info(
            f"Generated fingerprint for "
            f"{file_path.name}"
        )

        return fingerprint

    @measure_latency(
        "generate_metadata"
    )
    def generate_metadata(
        self,
        file_path: Path
    ) -> dict:

        stats = file_path.stat()

        return {
            "file_name": file_path.name,
            "file_path": str(file_path),
            "extension": file_path.suffix.lower(),
            "size_bytes": stats.st_size,
            "last_modified":
                datetime.fromtimestamp(
                    stats.st_mtime
                ).isoformat(),
            "fingerprint":
                self.generate_hash(
                    file_path
                )
        }