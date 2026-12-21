from typing import Literal

CreateKnowledgeBaseDocumentResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

CREATE_KNOWLEDGE_BASE_DOCUMENT_RESPONSE_401_ERROR_VALUES: set[
    CreateKnowledgeBaseDocumentResponse401Error
] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_create_knowledge_base_document_response_401_error(
    value: str,
) -> CreateKnowledgeBaseDocumentResponse401Error:
    if value in CREATE_KNOWLEDGE_BASE_DOCUMENT_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_KNOWLEDGE_BASE_DOCUMENT_RESPONSE_401_ERROR_VALUES!r}"
    )
