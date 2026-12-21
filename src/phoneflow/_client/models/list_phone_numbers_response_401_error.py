from typing import Literal

ListPhoneNumbersResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

LIST_PHONE_NUMBERS_RESPONSE_401_ERROR_VALUES: set[
    ListPhoneNumbersResponse401Error
] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_list_phone_numbers_response_401_error(
    value: str,
) -> ListPhoneNumbersResponse401Error:
    if value in LIST_PHONE_NUMBERS_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_PHONE_NUMBERS_RESPONSE_401_ERROR_VALUES!r}"
    )
