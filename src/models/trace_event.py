
# Tracing, Latency Monitoring, Auditability

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class TraceEvent:

    trace_id: str

    operation: str

    status: str

    started_at: datetime

    duration_ms: float

    document_id: Optional[str] = None

    chunk_id: Optional[str] = None

    error: Optional[str] = None