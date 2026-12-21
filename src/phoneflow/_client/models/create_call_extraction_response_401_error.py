from typing import Literal

CreateCallExtractionResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

CREATE_CALL_EXTRACTION_RESPONSE_401_ERROR_VALUES: set[
    CreateCallExtractionResponse401Error
] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_create_call_extraction_response_401_error(
    value: str,
) -> CreateCallExtractionResponse401Error:
    if value in CREATE_CALL_EXTRACTION_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_CALL_EXTRACTION_RESPONSE_401_ERROR_VALUES!r}"
    )
