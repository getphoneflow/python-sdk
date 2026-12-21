from typing import Literal

CallDetailChannel = Literal["phone_call", "web_call"]

CALL_DETAIL_CHANNEL_VALUES: set[CallDetailChannel] = {
    "phone_call",
    "web_call",
}


def check_call_detail_channel(value: str) -> CallDetailChannel:
    if value in CALL_DETAIL_CHANNEL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CALL_DETAIL_CHANNEL_VALUES!r}"
    )
