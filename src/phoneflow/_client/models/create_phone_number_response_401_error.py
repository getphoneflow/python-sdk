from typing import Literal

CreatePhoneNumberResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

CREATE_PHONE_NUMBER_RESPONSE_401_ERROR_VALUES: set[
    CreatePhoneNumberResponse401Error
] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_create_phone_number_response_401_error(
    value: str,
) -> CreatePhoneNumberResponse401Error:
    if value in CREATE_PHONE_NUMBER_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_PHONE_NUMBER_RESPONSE_401_ERROR_VALUES!r}"
    )
