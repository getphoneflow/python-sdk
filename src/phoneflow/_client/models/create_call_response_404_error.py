from typing import Literal

CreateCallResponse404Error = Literal[
    "Agent not found", "Agent version not found", "Phone number not found"
]

CREATE_CALL_RESPONSE_404_ERROR_VALUES: set[CreateCallResponse404Error] = {
    "Agent not found",
    "Agent version not found",
    "Phone number not found",
}


def check_create_call_response_404_error(
    value: str,
) -> CreateCallResponse404Error:
    if value in CREATE_CALL_RESPONSE_404_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_CALL_RESPONSE_404_ERROR_VALUES!r}"
    )
