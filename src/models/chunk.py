
# Represents the final embedding unit

from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class Chunk:

    chunk_id: str

    document_id: str

    section_id: str

    content: str

    metadata: Dict[str, Any]