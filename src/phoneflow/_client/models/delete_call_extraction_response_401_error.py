from typing import Literal

DeleteCallExtractionResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

DELETE_CALL_EXTRACTION_RESPONSE_401_ERROR_VALUES: set[
    DeleteCallExtractionResponse401Error
] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_delete_call_extraction_response_401_error(
    value: str,
) -> DeleteCallExtractionResponse401Error:
    if value in DELETE_CALL_EXTRACTION_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DELETE_CALL_EXTRACTION_RESPONSE_401_ERROR_VALUES!r}"
    )
