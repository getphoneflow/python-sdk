from typing import Literal

DownloadKnowledgeBaseDocumentResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

DOWNLOAD_KNOWLEDGE_BASE_DOCUMENT_RESPONSE_401_ERROR_VALUES: set[
    DownloadKnowledgeBaseDocumentResponse401Error
] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_download_knowledge_base_document_response_401_error(
    value: str,
) -> DownloadKnowledgeBaseDocumentResponse401Error:
    if value in DOWNLOAD_KNOWLEDGE_BASE_DOCUMENT_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DOWNLOAD_KNOWLEDGE_BASE_DOCUMENT_RESPONSE_401_ERROR_VALUES!r}"
    )
