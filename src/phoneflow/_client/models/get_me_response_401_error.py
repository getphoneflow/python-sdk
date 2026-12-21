from typing import Literal

GetMeResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

GET_ME_RESPONSE_401_ERROR_VALUES: set[GetMeResponse401Error] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_get_me_response_401_error(value: str) -> GetMeResponse401Error:
    if value in GET_ME_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ME_RESPONSE_401_ERROR_VALUES!r}"
    )
