from typing import Literal

CallChannel = Literal["phone_call", "web_call"]

CALL_CHANNEL_VALUES: set[CallChannel] = {
    "phone_call",
    "web_call",
}


def check_call_channel(value: str) -> CallChannel:
    if value in CALL_CHANNEL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CALL_CHANNEL_VALUES!r}"
    )
