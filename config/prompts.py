
SUMMARY_PROMPT = """
Summarize this document in 2 concise paragraphs.

Document:
{text}
"""

QUERY_EXPANSION_PROMPT = """
Generate alternate search terms.

Question:
{query}
"""

ANSWER_PROMPT = """
You are a RAG assistant.

Context:
{context}

Question:
{question}

Answer using only the provided context.
"""