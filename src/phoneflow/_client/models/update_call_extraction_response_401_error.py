from typing import Literal

UpdateCallExtractionResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

UPDATE_CALL_EXTRACTION_RESPONSE_401_ERROR_VALUES: set[
    UpdateCallExtractionResponse401Error
] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_update_call_extraction_response_401_error(
    value: str,
) -> UpdateCallExtractionResponse401Error:
    if value in UPDATE_CALL_EXTRACTION_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {UPDATE_CALL_EXTRACTION_RESPONSE_401_ERROR_VALUES!r}"
    )
