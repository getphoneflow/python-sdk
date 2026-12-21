from typing import Literal

CallDetailExtractionResultsItemStatus = Literal[
    "completed", "failed", "pending"
]

CALL_DETAIL_EXTRACTION_RESULTS_ITEM_STATUS_VALUES: set[
    CallDetailExtractionResultsItemStatus
] = {
    "completed",
    "failed",
    "pending",
}


def check_call_detail_extraction_results_item_status(
    value: str,
) -> CallDetailExtractionResultsItemStatus:
    if value in CALL_DETAIL_EXTRACTION_RESULTS_ITEM_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CALL_DETAIL_EXTRACTION_RESULTS_ITEM_STATUS_VALUES!r}"
    )
