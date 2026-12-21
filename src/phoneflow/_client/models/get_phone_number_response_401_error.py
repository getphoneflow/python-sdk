from typing import Literal

GetPhoneNumberResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

GET_PHONE_NUMBER_RESPONSE_401_ERROR_VALUES: set[
    GetPhoneNumberResponse401Error
] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_get_phone_number_response_401_error(
    value: str,
) -> GetPhoneNumberResponse401Error:
    if value in GET_PHONE_NUMBER_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_PHONE_NUMBER_RESPONSE_401_ERROR_VALUES!r}"
    )
