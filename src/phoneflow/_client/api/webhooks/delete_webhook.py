from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_webhook_response_200 import DeleteWebhookResponse200
from ...models.delete_webhook_response_400 import DeleteWebhookResponse400
from ...models.delete_webhook_response_401 import DeleteWebhookResponse401
from ...models.delete_webhook_response_403 import DeleteWebhookResponse403
from ...models.delete_webhook_response_404 import DeleteWebhookResponse404
from ...models.delete_webhook_response_429 import DeleteWebhookResponse429
from ...models.delete_webhook_response_500 import DeleteWebhookResponse500
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/webhooks/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    DeleteWebhookResponse200
    | DeleteWebhookResponse400
    | DeleteWebhookResponse401
    | DeleteWebhookResponse403
    | DeleteWebhookResponse404
    | DeleteWebhookResponse429
    | DeleteWebhookResponse500
    | None
):
    if response.status_code == 200:
        response_200 = DeleteWebhookResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = DeleteWebhookResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = DeleteWebhookResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = DeleteWebhookResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = DeleteWebhookResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = DeleteWebhookResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = DeleteWebhookResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    DeleteWebhookResponse200
    | DeleteWebhookResponse400
    | DeleteWebhookResponse401
    | DeleteWebhookResponse403
    | DeleteWebhookResponse404
    | DeleteWebhookResponse429
    | DeleteWebhookResponse500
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
    DeleteWebhookResponse200
    | DeleteWebhookResponse400
    | DeleteWebhookResponse401
    | DeleteWebhookResponse403
    | DeleteWebhookResponse404
    | DeleteWebhookResponse429
    | DeleteWebhookResponse500
]:
    """Delete a webhook

     Deletes the webhook. Pending deliveries are not sent.

    Args:
        id (UUID):  Example: 3f6a1c9e-8b2d-4e7f-a5c3-1d9b0e4f7a62.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteWebhookResponse200 | DeleteWebhookResponse400 | DeleteWebhookResponse401 | DeleteWebhookResponse403 | DeleteWebhookResponse404 | DeleteWebhookResponse429 | DeleteWebhookResponse500]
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
    DeleteWebhookResponse200
    | DeleteWebhookResponse400
    | DeleteWebhookResponse401
    | DeleteWebhookResponse403
    | DeleteWebhookResponse404
    | DeleteWebhookResponse429
    | DeleteWebhookResponse500
    | None
):
    """Delete a webhook

     Deletes the webhook. Pending deliveries are not sent.

    Args:
        id (UUID):  Example: 3f6a1c9e-8b2d-4e7f-a5c3-1d9b0e4f7a62.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteWebhookResponse200 | DeleteWebhookResponse400 | DeleteWebhookResponse401 | DeleteWebhookResponse403 | DeleteWebhookResponse404 | DeleteWebhookResponse429 | DeleteWebhookResponse500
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
    DeleteWebhookResponse200
    | DeleteWebhookResponse400
    | DeleteWebhookResponse401
    | DeleteWebhookResponse403
    | DeleteWebhookResponse404
    | DeleteWebhookResponse429
    | DeleteWebhookResponse500
]:
    """Delete a webhook

     Deletes the webhook. Pending deliveries are not sent.

    Args:
        id (UUID):  Example: 3f6a1c9e-8b2d-4e7f-a5c3-1d9b0e4f7a62.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteWebhookResponse200 | DeleteWebhookResponse400 | DeleteWebhookResponse401 | DeleteWebhookResponse403 | DeleteWebhookResponse404 | DeleteWebhookResponse429 | DeleteWebhookResponse500]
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
    DeleteWebhookResponse200
    | DeleteWebhookResponse400
    | DeleteWebhookResponse401
    | DeleteWebhookResponse403
    | DeleteWebhookResponse404
    | DeleteWebhookResponse429
    | DeleteWebhookResponse500
    | None
):
    """Delete a webhook

     Deletes the webhook. Pending deliveries are not sent.

    Args:
        id (UUID):  Example: 3f6a1c9e-8b2d-4e7f-a5c3-1d9b0e4f7a62.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteWebhookResponse200 | DeleteWebhookResponse400 | DeleteWebhookResponse401 | DeleteWebhookResponse403 | DeleteWebhookResponse404 | DeleteWebhookResponse429 | DeleteWebhookResponse500
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
