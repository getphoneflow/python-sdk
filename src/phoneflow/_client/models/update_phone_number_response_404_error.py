from typing import Literal

UpdatePhoneNumberResponse404Error = Literal[
    "Agent not found", "Agent version not found", "Phone number not found"
]

UPDATE_PHONE_NUMBER_RESPONSE_404_ERROR_VALUES: set[
    UpdatePhoneNumberResponse404Error
] = {
    "Agent not found",
    "Agent version not found",
    "Phone number not found",
}


def check_update_phone_number_response_404_error(
    value: str,
) -> UpdatePhoneNumberResponse404Error:
    if value in UPDATE_PHONE_NUMBER_RESPONSE_404_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {UPDATE_PHONE_NUMBER_RESPONSE_404_ERROR_VALUES!r}"
    )
