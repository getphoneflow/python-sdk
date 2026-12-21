from typing import Literal

CreateWebhookBodyEventsItem = Literal[
    "call.ended", "call.extraction_completed", "call.started"
]

CREATE_WEBHOOK_BODY_EVENTS_ITEM_VALUES: set[CreateWebhookBodyEventsItem] = {
    "call.ended",
    "call.extraction_completed",
    "call.started",
}


def check_create_webhook_body_events_item(
    value: str,
) -> CreateWebhookBodyEventsItem:
    if value in CREATE_WEBHOOK_BODY_EVENTS_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_WEBHOOK_BODY_EVENTS_ITEM_VALUES!r}"
    )
