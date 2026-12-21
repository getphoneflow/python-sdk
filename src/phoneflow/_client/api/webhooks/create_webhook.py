from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_webhook_body import CreateWebhookBody
from ...models.create_webhook_response_400 import CreateWebhookResponse400
from ...models.create_webhook_response_401 import CreateWebhookResponse401
from ...models.create_webhook_response_403 import CreateWebhookResponse403
from ...models.create_webhook_response_404 import CreateWebhookResponse404
from ...models.create_webhook_response_429 import CreateWebhookResponse429
from ...models.create_webhook_response_500 import CreateWebhookResponse500
from ...models.created_webhook import CreatedWebhook
from typing import cast


def _get_kwargs(
    *,
    body: CreateWebhookBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/webhooks",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    CreateWebhookResponse400
    | CreateWebhookResponse401
    | CreateWebhookResponse403
    | CreateWebhookResponse404
    | CreateWebhookResponse429
    | CreateWebhookResponse500
    | CreatedWebhook
    | None
):
    if response.status_code == 201:
        response_201 = CreatedWebhook.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = CreateWebhookResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = CreateWebhookResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = CreateWebhookResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = CreateWebhookResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = CreateWebhookResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = CreateWebhookResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    CreateWebhookResponse400
    | CreateWebhookResponse401
    | CreateWebhookResponse403
    | CreateWebhookResponse404
    | CreateWebhookResponse429
    | CreateWebhookResponse500
    | CreatedWebhook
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
    body: CreateWebhookBody,
) -> Response[
    CreateWebhookResponse400
    | CreateWebhookResponse401
    | CreateWebhookResponse403
    | CreateWebhookResponse404
    | CreateWebhookResponse429
    | CreateWebhookResponse500
    | CreatedWebhook
]:
    """Create a webhook

     Creates a webhook that receives call events.

    Each event is a POST request with the JSON body `{ id, type, createdAt, data }`, where `data` is the
    call as returned by `GET /v1/calls/{id}`. Requests are signed with [Standard
    Webhooks](https://www.standardwebhooks.com/) using the `secret`, returned only in this response.

    5xx, 408 and 429 responses, timeouts (10 seconds) and network errors are retried for about 15
    minutes. Use `webhook-id` to ignore duplicates.

    Args:
        body (CreateWebhookBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateWebhookResponse400 | CreateWebhookResponse401 | CreateWebhookResponse403 | CreateWebhookResponse404 | CreateWebhookResponse429 | CreateWebhookResponse500 | CreatedWebhook]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CreateWebhookBody,
) -> (
    CreateWebhookResponse400
    | CreateWebhookResponse401
    | CreateWebhookResponse403
    | CreateWebhookResponse404
    | CreateWebhookResponse429
    | CreateWebhookResponse500
    | CreatedWebhook
    | None
):
    """Create a webhook

     Creates a webhook that receives call events.

    Each event is a POST request with the JSON body `{ id, type, createdAt, data }`, where `data` is the
    call as returned by `GET /v1/calls/{id}`. Requests are signed with [Standard
    Webhooks](https://www.standardwebhooks.com/) using the `secret`, returned only in this response.

    5xx, 408 and 429 responses, timeouts (10 seconds) and network errors are retried for about 15
    minutes. Use `webhook-id` to ignore duplicates.

    Args:
        body (CreateWebhookBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateWebhookResponse400 | CreateWebhookResponse401 | CreateWebhookResponse403 | CreateWebhookResponse404 | CreateWebhookResponse429 | CreateWebhookResponse500 | CreatedWebhook
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateWebhookBody,
) -> Response[
    CreateWebhookResponse400
    | CreateWebhookResponse401
    | CreateWebhookResponse403
    | CreateWebhookResponse404
    | CreateWebhookResponse429
    | CreateWebhookResponse500
    | CreatedWebhook
]:
    """Create a webhook

     Creates a webhook that receives call events.

    Each event is a POST request with the JSON body `{ id, type, createdAt, data }`, where `data` is the
    call as returned by `GET /v1/calls/{id}`. Requests are signed with [Standard
    Webhooks](https://www.standardwebhooks.com/) using the `secret`, returned only in this response.

    5xx, 408 and 429 responses, timeouts (10 seconds) and network errors are retried for about 15
    minutes. Use `webhook-id` to ignore duplicates.

    Args:
        body (CreateWebhookBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateWebhookResponse400 | CreateWebhookResponse401 | CreateWebhookResponse403 | CreateWebhookResponse404 | CreateWebhookResponse429 | CreateWebhookResponse500 | CreatedWebhook]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateWebhookBody,
) -> (
    CreateWebhookResponse400
    | CreateWebhookResponse401
    | CreateWebhookResponse403
    | CreateWebhookResponse404
    | CreateWebhookResponse429
    | CreateWebhookResponse500
    | CreatedWebhook
    | None
):
    """Create a webhook

     Creates a webhook that receives call events.

    Each event is a POST request with the JSON body `{ id, type, createdAt, data }`, where `data` is the
    call as returned by `GET /v1/calls/{id}`. Requests are signed with [Standard
    Webhooks](https://www.standardwebhooks.com/) using the `secret`, returned only in this response.

    5xx, 408 and 429 responses, timeouts (10 seconds) and network errors are retried for about 15
    minutes. Use `webhook-id` to ignore duplicates.

    Args:
        body (CreateWebhookBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateWebhookResponse400 | CreateWebhookResponse401 | CreateWebhookResponse403 | CreateWebhookResponse404 | CreateWebhookResponse429 | CreateWebhookResponse500 | CreatedWebhook
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
