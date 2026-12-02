
# Represents a user question

from dataclasses import dataclass


@dataclass
class Query:

    query_text: str

    session_id: str

    query_type: str = "GENERAL"