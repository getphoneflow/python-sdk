from typing import Literal

ListBatchCallsResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

LIST_BATCH_CALLS_RESPONSE_401_ERROR_VALUES: set[
    ListBatchCallsResponse401Error
] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_list_batch_calls_response_401_error(
    value: str,
) -> ListBatchCallsResponse401Error:
    if value in LIST_BATCH_CALLS_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_BATCH_CALLS_RESPONSE_401_ERROR_VALUES!r}"
    )
