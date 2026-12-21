"""Python client for the Phoneflow public API"""

import os

from ._client.api import AsyncPhoneflowClient, PhoneflowClient, PhoneflowError
from ._client.client import AuthenticatedClient
from ._client.types import File

__all__ = ["AsyncPhoneflow", "File", "Phoneflow", "PhoneflowError"]

DEFAULT_BASE_URL = "https://api.getphoneflow.com"


def _client(api_key: str | None, base_url: str) -> AuthenticatedClient:
    api_key = api_key or os.environ.get("PHONEFLOW_API_KEY")
    if not api_key:
        raise ValueError(
            "Missing API key. Pass `api_key` or set the PHONEFLOW_API_KEY "
            "environment variable."
        )
    return AuthenticatedClient(
        base_url=base_url,
        token=api_key,
        prefix="",
        auth_header_name="x-api-key",
    )


class Phoneflow(PhoneflowClient):
    """Phoneflow API client.

    The API key defaults to the PHONEFLOW_API_KEY environment variable.
    """

    def __init__(
        self, *, api_key: str | None = None, base_url: str = DEFAULT_BASE_URL
    ) -> None:
        super().__init__(_client(api_key, base_url))


class AsyncPhoneflow(AsyncPhoneflowClient):
    """Async Phoneflow API client.

    The API key defaults to the PHONEFLOW_API_KEY environment variable.
    """

    def __init__(
        self, *, api_key: str | None = None, base_url: str = DEFAULT_BASE_URL
    ) -> None:
        super().__init__(_client(api_key, base_url))
