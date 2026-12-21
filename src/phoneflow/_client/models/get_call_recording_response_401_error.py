from typing import Literal

GetCallRecordingResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

GET_CALL_RECORDING_RESPONSE_401_ERROR_VALUES: set[
    GetCallRecordingResponse401Error
] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_get_call_recording_response_401_error(
    value: str,
) -> GetCallRecordingResponse401Error:
    if value in GET_CALL_RECORDING_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_CALL_RECORDING_RESPONSE_401_ERROR_VALUES!r}"
    )
