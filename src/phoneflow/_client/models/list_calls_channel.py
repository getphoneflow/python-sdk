from typing import Literal

ListCallsChannel = Literal["phone_call", "web_call"]

LIST_CALLS_CHANNEL_VALUES: set[ListCallsChannel] = {
    "phone_call",
    "web_call",
}


def check_list_calls_channel(value: str) -> ListCallsChannel:
    if value in LIST_CALLS_CHANNEL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_CALLS_CHANNEL_VALUES!r}"
    )
