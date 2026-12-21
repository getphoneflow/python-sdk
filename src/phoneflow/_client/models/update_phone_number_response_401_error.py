from typing import Literal

UpdatePhoneNumberResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

UPDATE_PHONE_NUMBER_RESPONSE_401_ERROR_VALUES: set[
    UpdatePhoneNumberResponse401Error
] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_update_phone_number_response_401_error(
    value: str,
) -> UpdatePhoneNumberResponse401Error:
    if value in UPDATE_PHONE_NUMBER_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {UPDATE_PHONE_NUMBER_RESPONSE_401_ERROR_VALUES!r}"
    )
