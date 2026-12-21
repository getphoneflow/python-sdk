from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.batch_call import BatchCall
from ...models.get_batch_call_response_400 import GetBatchCallResponse400
from ...models.get_batch_call_response_401 import GetBatchCallResponse401
from ...models.get_batch_call_response_403 import GetBatchCallResponse403
from ...models.get_batch_call_response_404 import GetBatchCallResponse404
from ...models.get_batch_call_response_429 import GetBatchCallResponse429
from ...models.get_batch_call_response_500 import GetBatchCallResponse500
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/batch-calls/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    BatchCall
    | GetBatchCallResponse400
    | GetBatchCallResponse401
    | GetBatchCallResponse403
    | GetBatchCallResponse404
    | GetBatchCallResponse429
    | GetBatchCallResponse500
    | None
):
    if response.status_code == 200:
        response_200 = BatchCall.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetBatchCallResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetBatchCallResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetBatchCallResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetBatchCallResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = GetBatchCallResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetBatchCallResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    BatchCall
    | GetBatchCallResponse400
    | GetBatchCallResponse401
    | GetBatchCallResponse403
    | GetBatchCallResponse404
    | GetBatchCallResponse429
    | GetBatchCallResponse500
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
    BatchCall
    | GetBatchCallResponse400
    | GetBatchCallResponse401
    | GetBatchCallResponse403
    | GetBatchCallResponse404
    | GetBatchCallResponse429
    | GetBatchCallResponse500
]:
    """Get a batch call

     Returns the batch call.

    Args:
        id (UUID):  Example: 8e4c2a6f-1b3d-4f9a-b5e7-0d2c8a4f6b13.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BatchCall | GetBatchCallResponse400 | GetBatchCallResponse401 | GetBatchCallResponse403 | GetBatchCallResponse404 | GetBatchCallResponse429 | GetBatchCallResponse500]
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
    BatchCall
    | GetBatchCallResponse400
    | GetBatchCallResponse401
    | GetBatchCallResponse403
    | GetBatchCallResponse404
    | GetBatchCallResponse429
    | GetBatchCallResponse500
    | None
):
    """Get a batch call

     Returns the batch call.

    Args:
        id (UUID):  Example: 8e4c2a6f-1b3d-4f9a-b5e7-0d2c8a4f6b13.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BatchCall | GetBatchCallResponse400 | GetBatchCallResponse401 | GetBatchCallResponse403 | GetBatchCallResponse404 | GetBatchCallResponse429 | GetBatchCallResponse500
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
    BatchCall
    | GetBatchCallResponse400
    | GetBatchCallResponse401
    | GetBatchCallResponse403
    | GetBatchCallResponse404
    | GetBatchCallResponse429
    | GetBatchCallResponse500
]:
    """Get a batch call

     Returns the batch call.

    Args:
        id (UUID):  Example: 8e4c2a6f-1b3d-4f9a-b5e7-0d2c8a4f6b13.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BatchCall | GetBatchCallResponse400 | GetBatchCallResponse401 | GetBatchCallResponse403 | GetBatchCallResponse404 | GetBatchCallResponse429 | GetBatchCallResponse500]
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
    BatchCall
    | GetBatchCallResponse400
    | GetBatchCallResponse401
    | GetBatchCallResponse403
    | GetBatchCallResponse404
    | GetBatchCallResponse429
    | GetBatchCallResponse500
    | None
):
    """Get a batch call

     Returns the batch call.

    Args:
        id (UUID):  Example: 8e4c2a6f-1b3d-4f9a-b5e7-0d2c8a4f6b13.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BatchCall | GetBatchCallResponse400 | GetBatchCallResponse401 | GetBatchCallResponse403 | GetBatchCallResponse404 | GetBatchCallResponse429 | GetBatchCallResponse500
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
