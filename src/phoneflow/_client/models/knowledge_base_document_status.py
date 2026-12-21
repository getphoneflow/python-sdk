from typing import Literal

KnowledgeBaseDocumentStatus = Literal["failed", "processing", "ready"]

KNOWLEDGE_BASE_DOCUMENT_STATUS_VALUES: set[KnowledgeBaseDocumentStatus] = {
    "failed",
    "processing",
    "ready",
}


def check_knowledge_base_document_status(
    value: str,
) -> KnowledgeBaseDocumentStatus:
    if value in KNOWLEDGE_BASE_DOCUMENT_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {KNOWLEDGE_BASE_DOCUMENT_STATUS_VALUES!r}"
    )
