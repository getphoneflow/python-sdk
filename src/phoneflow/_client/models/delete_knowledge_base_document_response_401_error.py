from typing import Literal

DeleteKnowledgeBaseDocumentResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

DELETE_KNOWLEDGE_BASE_DOCUMENT_RESPONSE_401_ERROR_VALUES: set[
    DeleteKnowledgeBaseDocumentResponse401Error
] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_delete_knowledge_base_document_response_401_error(
    value: str,
) -> DeleteKnowledgeBaseDocumentResponse401Error:
    if value in DELETE_KNOWLEDGE_BASE_DOCUMENT_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DELETE_KNOWLEDGE_BASE_DOCUMENT_RESPONSE_401_ERROR_VALUES!r}"
    )
