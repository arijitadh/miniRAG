
# Represents an entire source document

from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, Any


@dataclass
class Document:

    document_id: str

    source_file: str

    file_type: str

    content: str

    metadata: Dict[str, Any] = field(
        default_factory=dict
    )

    created_at: datetime = field(
        default_factory=datetime.utcnow
    )