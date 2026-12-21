from typing import Literal

ListKnowledgeBaseDocumentsResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

LIST_KNOWLEDGE_BASE_DOCUMENTS_RESPONSE_401_ERROR_VALUES: set[
    ListKnowledgeBaseDocumentsResponse401Error
] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_list_knowledge_base_documents_response_401_error(
    value: str,
) -> ListKnowledgeBaseDocumentsResponse401Error:
    if value in LIST_KNOWLEDGE_BASE_DOCUMENTS_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_KNOWLEDGE_BASE_DOCUMENTS_RESPONSE_401_ERROR_VALUES!r}"
    )
