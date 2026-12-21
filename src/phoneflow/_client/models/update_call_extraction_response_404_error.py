from typing import Literal

UpdateCallExtractionResponse404Error = Literal[
    "Agent not found", "Call extraction not found"
]

UPDATE_CALL_EXTRACTION_RESPONSE_404_ERROR_VALUES: set[
    UpdateCallExtractionResponse404Error
] = {
    "Agent not found",
    "Call extraction not found",
}


def check_update_call_extraction_response_404_error(
    value: str,
) -> UpdateCallExtractionResponse404Error:
    if value in UPDATE_CALL_EXTRACTION_RESPONSE_404_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {UPDATE_CALL_EXTRACTION_RESPONSE_404_ERROR_VALUES!r}"
    )
