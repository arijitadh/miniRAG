
# Represents a logical section.

from dataclasses import dataclass
from typing import Optional


@dataclass
class Section:

    section_id: str

    document_id: str

    heading: str

    content: str

    parent_section_id: Optional[str] = None

    level: int = 1