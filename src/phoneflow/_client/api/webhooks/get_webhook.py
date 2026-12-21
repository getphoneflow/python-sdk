from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_webhook_response_400 import GetWebhookResponse400
from ...models.get_webhook_response_401 import GetWebhookResponse401
from ...models.get_webhook_response_403 import GetWebhookResponse403
from ...models.get_webhook_response_404 import GetWebhookResponse404
from ...models.get_webhook_response_429 import GetWebhookResponse429
from ...models.get_webhook_response_500 import GetWebhookResponse500
from ...models.webhook import Webhook
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/webhooks/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    GetWebhookResponse400
    | GetWebhookResponse401
    | GetWebhookResponse403
    | GetWebhookResponse404
    | GetWebhookResponse429
    | GetWebhookResponse500
    | Webhook
    | None
):
    if response.status_code == 200:
        response_200 = Webhook.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetWebhookResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetWebhookResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetWebhookResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetWebhookResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = GetWebhookResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetWebhookResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    GetWebhookResponse400
    | GetWebhookResponse401
    | GetWebhookResponse403
    | GetWebhookResponse404
    | GetWebhookResponse429
    | GetWebhookResponse500
    | Webhook
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[
    GetWebhookResponse400
    | GetWebhookResponse401
    | GetWebhookResponse403
    | GetWebhookResponse404
    | GetWebhookResponse429
    | GetWebhookResponse500
    | Webhook
]:
    """Get a webhook

     Returns the webhook.

    Args:
        id (UUID):  Example: 3f6a1c9e-8b2d-4e7f-a5c3-1d9b0e4f7a62.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetWebhookResponse400 | GetWebhookResponse401 | GetWebhookResponse403 | GetWebhookResponse404 | GetWebhookResponse429 | GetWebhookResponse500 | Webhook]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> (
    GetWebhookResponse400
    | GetWebhookResponse401
    | GetWebhookResponse403
    | GetWebhookResponse404
    | GetWebhookResponse429
    | GetWebhookResponse500
    | Webhook
    | None
):
    """Get a webhook

     Returns the webhook.

    Args:
        id (UUID):  Example: 3f6a1c9e-8b2d-4e7f-a5c3-1d9b0e4f7a62.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetWebhookResponse400 | GetWebhookResponse401 | GetWebhookResponse403 | GetWebhookResponse404 | GetWebhookResponse429 | GetWebhookResponse500 | Webhook
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[
    GetWebhookResponse400
    | GetWebhookResponse401
    | GetWebhookResponse403
    | GetWebhookResponse404
    | GetWebhookResponse429
    | GetWebhookResponse500
    | Webhook
]:
    """Get a webhook

     Returns the webhook.

    Args:
        id (UUID):  Example: 3f6a1c9e-8b2d-4e7f-a5c3-1d9b0e4f7a62.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetWebhookResponse400 | GetWebhookResponse401 | GetWebhookResponse403 | GetWebhookResponse404 | GetWebhookResponse429 | GetWebhookResponse500 | Webhook]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> (
    GetWebhookResponse400
    | GetWebhookResponse401
    | GetWebhookResponse403
    | GetWebhookResponse404
    | GetWebhookResponse429
    | GetWebhookResponse500
    | Webhook
    | None
):
    """Get a webhook

     Returns the webhook.

    Args:
        id (UUID):  Example: 3f6a1c9e-8b2d-4e7f-a5c3-1d9b0e4f7a62.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetWebhookResponse400 | GetWebhookResponse401 | GetWebhookResponse403 | GetWebhookResponse404 | GetWebhookResponse429 | GetWebhookResponse500 | Webhook
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
