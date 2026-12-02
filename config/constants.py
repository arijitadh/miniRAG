"""
constants.py
"""

SUPPORTED_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".xlsx",
    ".txt",
    #".html",
    #".htm"
}

DOCUMENT_STATUS = {
    "NEW",
    "INDEXED",
    "FAILED",
    "DUPLICATE"
}

TRACE_OPERATIONS = {
    "LOAD",
    "OCR",
    "CLEAN",
    "STRUCTURE",
    "CHUNK",
    "EMBED",
    "INDEX",
    "RETRIEVE",
    "RERANK",
    "GENERATE"
}