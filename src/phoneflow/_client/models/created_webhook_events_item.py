from typing import Literal

CreatedWebhookEventsItem = Literal[
    "call.ended", "call.extraction_completed", "call.started"
]

CREATED_WEBHOOK_EVENTS_ITEM_VALUES: set[CreatedWebhookEventsItem] = {
    "call.ended",
    "call.extraction_completed",
    "call.started",
}


def check_created_webhook_events_item(value: str) -> CreatedWebhookEventsItem:
    if value in CREATED_WEBHOOK_EVENTS_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATED_WEBHOOK_EVENTS_ITEM_VALUES!r}"
    )
