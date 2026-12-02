
"""
tracing.py
"""

import uuid

from datetime import datetime


def create_trace():

    return str(uuid.uuid4())


def trace_event(
    trace_id,
    operation,
    document_id,
    status,
    duration_ms=None,
    error=None
):

    return {
        "trace_id": trace_id,
        "operation": operation,
        "document_id": document_id,
        "status": status,
        "duration_ms": duration_ms,
        "error": error,
        "timestamp": datetime.utcnow().isoformat()
    }