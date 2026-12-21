from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.batch_call import BatchCall
from ...models.create_batch_call_body import CreateBatchCallBody
from ...models.create_batch_call_response_400 import CreateBatchCallResponse400
from ...models.create_batch_call_response_401 import CreateBatchCallResponse401
from ...models.create_batch_call_response_402 import CreateBatchCallResponse402
from ...models.create_batch_call_response_403 import CreateBatchCallResponse403
from ...models.create_batch_call_response_404 import CreateBatchCallResponse404
from ...models.create_batch_call_response_422 import CreateBatchCallResponse422
from ...models.create_batch_call_response_429 import CreateBatchCallResponse429
from ...models.create_batch_call_response_500 import CreateBatchCallResponse500
from typing import cast


def _get_kwargs(
    *,
    body: CreateBatchCallBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/batch-calls",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    BatchCall
    | CreateBatchCallResponse400
    | CreateBatchCallResponse401
    | CreateBatchCallResponse402
    | CreateBatchCallResponse403
    | CreateBatchCallResponse404
    | CreateBatchCallResponse422
    | CreateBatchCallResponse429
    | CreateBatchCallResponse500
    | None
):
    if response.status_code == 201:
        response_201 = BatchCall.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = CreateBatchCallResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = CreateBatchCallResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = CreateBatchCallResponse402.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = CreateBatchCallResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = CreateBatchCallResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = CreateBatchCallResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = CreateBatchCallResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = CreateBatchCallResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    BatchCall
    | CreateBatchCallResponse400
    | CreateBatchCallResponse401
    | CreateBatchCallResponse402
    | CreateBatchCallResponse403
    | CreateBatchCallResponse404
    | CreateBatchCallResponse422
    | CreateBatchCallResponse429
    | CreateBatchCallResponse500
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
    body: CreateBatchCallBody,
) -> Response[
    BatchCall
    | CreateBatchCallResponse400
    | CreateBatchCallResponse401
    | CreateBatchCallResponse402
    | CreateBatchCallResponse403
    | CreateBatchCallResponse404
    | CreateBatchCallResponse422
    | CreateBatchCallResponse429
    | CreateBatchCallResponse500
]:
    """Create a batch call

     Creates a batch call that calls every recipient right away or at `scheduledAt`.

    Args:
        body (CreateBatchCallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BatchCall | CreateBatchCallResponse400 | CreateBatchCallResponse401 | CreateBatchCallResponse402 | CreateBatchCallResponse403 | CreateBatchCallResponse404 | CreateBatchCallResponse422 | CreateBatchCallResponse429 | CreateBatchCallResponse500]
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
    body: CreateBatchCallBody,
) -> (
    BatchCall
    | CreateBatchCallResponse400
    | CreateBatchCallResponse401
    | CreateBatchCallResponse402
    | CreateBatchCallResponse403
    | CreateBatchCallResponse404
    | CreateBatchCallResponse422
    | CreateBatchCallResponse429
    | CreateBatchCallResponse500
    | None
):
    """Create a batch call

     Creates a batch call that calls every recipient right away or at `scheduledAt`.

    Args:
        body (CreateBatchCallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BatchCall | CreateBatchCallResponse400 | CreateBatchCallResponse401 | CreateBatchCallResponse402 | CreateBatchCallResponse403 | CreateBatchCallResponse404 | CreateBatchCallResponse422 | CreateBatchCallResponse429 | CreateBatchCallResponse500
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateBatchCallBody,
) -> Response[
    BatchCall
    | CreateBatchCallResponse400
    | CreateBatchCallResponse401
    | CreateBatchCallResponse402
    | CreateBatchCallResponse403
    | CreateBatchCallResponse404
    | CreateBatchCallResponse422
    | CreateBatchCallResponse429
    | CreateBatchCallResponse500
]:
    """Create a batch call

     Creates a batch call that calls every recipient right away or at `scheduledAt`.

    Args:
        body (CreateBatchCallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BatchCall | CreateBatchCallResponse400 | CreateBatchCallResponse401 | CreateBatchCallResponse402 | CreateBatchCallResponse403 | CreateBatchCallResponse404 | CreateBatchCallResponse422 | CreateBatchCallResponse429 | CreateBatchCallResponse500]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateBatchCallBody,
) -> (
    BatchCall
    | CreateBatchCallResponse400
    | CreateBatchCallResponse401
    | CreateBatchCallResponse402
    | CreateBatchCallResponse403
    | CreateBatchCallResponse404
    | CreateBatchCallResponse422
    | CreateBatchCallResponse429
    | CreateBatchCallResponse500
    | None
):
    """Create a batch call

     Creates a batch call that calls every recipient right away or at `scheduledAt`.

    Args:
        body (CreateBatchCallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BatchCall | CreateBatchCallResponse400 | CreateBatchCallResponse401 | CreateBatchCallResponse402 | CreateBatchCallResponse403 | CreateBatchCallResponse404 | CreateBatchCallResponse422 | CreateBatchCallResponse429 | CreateBatchCallResponse500
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
