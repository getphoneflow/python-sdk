from typing import Literal

GetBatchCallResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

GET_BATCH_CALL_RESPONSE_401_ERROR_VALUES: set[GetBatchCallResponse401Error] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_get_batch_call_response_401_error(
    value: str,
) -> GetBatchCallResponse401Error:
    if value in GET_BATCH_CALL_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_BATCH_CALL_RESPONSE_401_ERROR_VALUES!r}"
    )
