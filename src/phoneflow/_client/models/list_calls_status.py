from typing import Literal

ListCallsStatus = Literal["completed", "in_progress", "no_answer"]

LIST_CALLS_STATUS_VALUES: set[ListCallsStatus] = {
    "completed",
    "in_progress",
    "no_answer",
}


def check_list_calls_status(value: str) -> ListCallsStatus:
    if value in LIST_CALLS_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_CALLS_STATUS_VALUES!r}"
    )
