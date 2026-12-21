from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.list_webhooks_response_401 import ListWebhooksResponse401
from ...models.list_webhooks_response_403 import ListWebhooksResponse403
from ...models.list_webhooks_response_429 import ListWebhooksResponse429
from ...models.list_webhooks_response_500 import ListWebhooksResponse500
from ...models.webhook import Webhook
from typing import cast


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/webhooks",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    ListWebhooksResponse401
    | ListWebhooksResponse403
    | ListWebhooksResponse429
    | ListWebhooksResponse500
    | list[Webhook]
    | None
):
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = Webhook.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 401:
        response_401 = ListWebhooksResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ListWebhooksResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 429:
        response_429 = ListWebhooksResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ListWebhooksResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    ListWebhooksResponse401
    | ListWebhooksResponse403
    | ListWebhooksResponse429
    | ListWebhooksResponse500
    | list[Webhook]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[
    ListWebhooksResponse401
    | ListWebhooksResponse403
    | ListWebhooksResponse429
    | ListWebhooksResponse500
    | list[Webhook]
]:
    """List webhooks

     Returns all webhooks in the organization sorted by creation date.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWebhooksResponse401 | ListWebhooksResponse403 | ListWebhooksResponse429 | ListWebhooksResponse500 | list[Webhook]]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> (
    ListWebhooksResponse401
    | ListWebhooksResponse403
    | ListWebhooksResponse429
    | ListWebhooksResponse500
    | list[Webhook]
    | None
):
    """List webhooks

     Returns all webhooks in the organization sorted by creation date.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWebhooksResponse401 | ListWebhooksResponse403 | ListWebhooksResponse429 | ListWebhooksResponse500 | list[Webhook]
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[
    ListWebhooksResponse401
    | ListWebhooksResponse403
    | ListWebhooksResponse429
    | ListWebhooksResponse500
    | list[Webhook]
]:
    """List webhooks

     Returns all webhooks in the organization sorted by creation date.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWebhooksResponse401 | ListWebhooksResponse403 | ListWebhooksResponse429 | ListWebhooksResponse500 | list[Webhook]]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> (
    ListWebhooksResponse401
    | ListWebhooksResponse403
    | ListWebhooksResponse429
    | ListWebhooksResponse500
    | list[Webhook]
    | None
):
    """List webhooks

     Returns all webhooks in the organization sorted by creation date.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWebhooksResponse401 | ListWebhooksResponse403 | ListWebhooksResponse429 | ListWebhooksResponse500 | list[Webhook]
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
