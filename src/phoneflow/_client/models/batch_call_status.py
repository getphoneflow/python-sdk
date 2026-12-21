from typing import Literal

BatchCallStatus = Literal["scheduled", "triggered"]

BATCH_CALL_STATUS_VALUES: set[BatchCallStatus] = {
    "scheduled",
    "triggered",
}


def check_batch_call_status(value: str) -> BatchCallStatus:
    if value in BATCH_CALL_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BATCH_CALL_STATUS_VALUES!r}"
    )
