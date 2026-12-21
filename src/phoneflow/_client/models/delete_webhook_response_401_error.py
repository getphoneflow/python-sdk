from typing import Literal

DeleteWebhookResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

DELETE_WEBHOOK_RESPONSE_401_ERROR_VALUES: set[DeleteWebhookResponse401Error] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_delete_webhook_response_401_error(
    value: str,
) -> DeleteWebhookResponse401Error:
    if value in DELETE_WEBHOOK_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DELETE_WEBHOOK_RESPONSE_401_ERROR_VALUES!r}"
    )
