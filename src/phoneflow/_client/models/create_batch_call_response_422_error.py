from typing import Literal

CreateBatchCallResponse422Error = Literal[
    "Phone number has no SIP connection", "Scheduled time must be in the future"
]

CREATE_BATCH_CALL_RESPONSE_422_ERROR_VALUES: set[
    CreateBatchCallResponse422Error
] = {
    "Phone number has no SIP connection",
    "Scheduled time must be in the future",
}


def check_create_batch_call_response_422_error(
    value: str,
) -> CreateBatchCallResponse422Error:
    if value in CREATE_BATCH_CALL_RESPONSE_422_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_BATCH_CALL_RESPONSE_422_ERROR_VALUES!r}"
    )
