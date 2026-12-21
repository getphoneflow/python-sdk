from typing import Literal

WebhookEventsItem = Literal[
    "call.ended", "call.extraction_completed", "call.started"
]

WEBHOOK_EVENTS_ITEM_VALUES: set[WebhookEventsItem] = {
    "call.ended",
    "call.extraction_completed",
    "call.started",
}


def check_webhook_events_item(value: str) -> WebhookEventsItem:
    if value in WEBHOOK_EVENTS_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {WEBHOOK_EVENTS_ITEM_VALUES!r}"
    )
