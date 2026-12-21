from typing import Literal

CreatePhoneNumberResponse404Error = Literal[
    "Agent not found", "Agent version not found"
]

CREATE_PHONE_NUMBER_RESPONSE_404_ERROR_VALUES: set[
    CreatePhoneNumberResponse404Error
] = {
    "Agent not found",
    "Agent version not found",
}


def check_create_phone_number_response_404_error(
    value: str,
) -> CreatePhoneNumberResponse404Error:
    if value in CREATE_PHONE_NUMBER_RESPONSE_404_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_PHONE_NUMBER_RESPONSE_404_ERROR_VALUES!r}"
    )
