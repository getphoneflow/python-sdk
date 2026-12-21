from typing import Literal

CreateBatchCallResponse404Error = Literal[
    "Agent not found", "Agent version not found", "Phone number not found"
]

CREATE_BATCH_CALL_RESPONSE_404_ERROR_VALUES: set[
    CreateBatchCallResponse404Error
] = {
    "Agent not found",
    "Agent version not found",
    "Phone number not found",
}


def check_create_batch_call_response_404_error(
    value: str,
) -> CreateBatchCallResponse404Error:
    if value in CREATE_BATCH_CALL_RESPONSE_404_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_BATCH_CALL_RESPONSE_404_ERROR_VALUES!r}"
    )
