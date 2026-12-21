from typing import Literal

ListCallExtractionsResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

LIST_CALL_EXTRACTIONS_RESPONSE_401_ERROR_VALUES: set[
    ListCallExtractionsResponse401Error
] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_list_call_extractions_response_401_error(
    value: str,
) -> ListCallExtractionsResponse401Error:
    if value in LIST_CALL_EXTRACTIONS_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_CALL_EXTRACTIONS_RESPONSE_401_ERROR_VALUES!r}"
    )
