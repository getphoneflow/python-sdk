from typing import Literal

CallEndReasonType0 = Literal[
    "agent_hangup",
    "error",
    "max_duration",
    "no_answer",
    "silence_timeout",
    "transferred",
    "user_hangup",
]

CALL_END_REASON_TYPE_0_VALUES: set[CallEndReasonType0] = {
    "agent_hangup",
    "error",
    "max_duration",
    "no_answer",
    "silence_timeout",
    "transferred",
    "user_hangup",
}


def check_call_end_reason_type_0(value: str) -> CallEndReasonType0:
    if value in CALL_END_REASON_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CALL_END_REASON_TYPE_0_VALUES!r}"
    )
