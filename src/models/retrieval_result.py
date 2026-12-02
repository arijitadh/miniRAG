
# Represents retrieved chunks.

from dataclasses import dataclass
from typing import Optional


@dataclass
class RetrievalResult:

    chunk_id: str

    score: float

    content: str

    source_file: str

    page_number: Optional[int] = None