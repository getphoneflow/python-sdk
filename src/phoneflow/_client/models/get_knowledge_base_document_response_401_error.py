from typing import Literal

GetKnowledgeBaseDocumentResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

GET_KNOWLEDGE_BASE_DOCUMENT_RESPONSE_401_ERROR_VALUES: set[
    GetKnowledgeBaseDocumentResponse401Error
] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_get_knowledge_base_document_response_401_error(
    value: str,
) -> GetKnowledgeBaseDocumentResponse401Error:
    if value in GET_KNOWLEDGE_BASE_DOCUMENT_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_KNOWLEDGE_BASE_DOCUMENT_RESPONSE_401_ERROR_VALUES!r}"
    )
