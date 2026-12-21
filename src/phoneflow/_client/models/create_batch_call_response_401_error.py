from typing import Literal

CreateBatchCallResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

CREATE_BATCH_CALL_RESPONSE_401_ERROR_VALUES: set[
    CreateBatchCallResponse401Error
] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_create_batch_call_response_401_error(
    value: str,
) -> CreateBatchCallResponse401Error:
    if value in CREATE_BATCH_CALL_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_BATCH_CALL_RESPONSE_401_ERROR_VALUES!r}"
    )
