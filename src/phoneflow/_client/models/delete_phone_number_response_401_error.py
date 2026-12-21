from typing import Literal

DeletePhoneNumberResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

DELETE_PHONE_NUMBER_RESPONSE_401_ERROR_VALUES: set[
    DeletePhoneNumberResponse401Error
] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_delete_phone_number_response_401_error(
    value: str,
) -> DeletePhoneNumberResponse401Error:
    if value in DELETE_PHONE_NUMBER_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DELETE_PHONE_NUMBER_RESPONSE_401_ERROR_VALUES!r}"
    )
