from typing import Literal

CallDetailStatus = Literal["completed", "in_progress", "no_answer"]

CALL_DETAIL_STATUS_VALUES: set[CallDetailStatus] = {
    "completed",
    "in_progress",
    "no_answer",
}


def check_call_detail_status(value: str) -> CallDetailStatus:
    if value in CALL_DETAIL_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CALL_DETAIL_STATUS_VALUES!r}"
    )
