from typing import Literal

CallDetailTranscriptType0ItemType0Role = Literal["assistant", "user"]

CALL_DETAIL_TRANSCRIPT_TYPE_0_ITEM_TYPE_0_ROLE_VALUES: set[
    CallDetailTranscriptType0ItemType0Role
] = {
    "assistant",
    "user",
}


def check_call_detail_transcript_type_0_item_type_0_role(
    value: str,
) -> CallDetailTranscriptType0ItemType0Role:
    if value in CALL_DETAIL_TRANSCRIPT_TYPE_0_ITEM_TYPE_0_ROLE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CALL_DETAIL_TRANSCRIPT_TYPE_0_ITEM_TYPE_0_ROLE_VALUES!r}"
    )
