from typing import Literal

EndCallResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

END_CALL_RESPONSE_401_ERROR_VALUES: set[EndCallResponse401Error] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_end_call_response_401_error(value: str) -> EndCallResponse401Error:
    if value in END_CALL_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {END_CALL_RESPONSE_401_ERROR_VALUES!r}"
    )
