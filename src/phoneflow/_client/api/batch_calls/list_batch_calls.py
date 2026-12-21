from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.batch_call import BatchCall
from ...models.list_batch_calls_response_401 import ListBatchCallsResponse401
from ...models.list_batch_calls_response_403 import ListBatchCallsResponse403
from ...models.list_batch_calls_response_429 import ListBatchCallsResponse429
from ...models.list_batch_calls_response_500 import ListBatchCallsResponse500
from typing import cast


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/batch-calls",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    ListBatchCallsResponse401
    | ListBatchCallsResponse403
    | ListBatchCallsResponse429
    | ListBatchCallsResponse500
    | list[BatchCall]
    | None
):
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = BatchCall.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 401:
        response_401 = ListBatchCallsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ListBatchCallsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 429:
        response_429 = ListBatchCallsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ListBatchCallsResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    ListBatchCallsResponse401
    | ListBatchCallsResponse403
    | ListBatchCallsResponse429
    | ListBatchCallsResponse500
    | list[BatchCall]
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
    ListBatchCallsResponse401
    | ListBatchCallsResponse403
    | ListBatchCallsResponse429
    | ListBatchCallsResponse500
    | list[BatchCall]
]:
    """List batch calls

     Returns all batch calls in the organization sorted by last updated.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListBatchCallsResponse401 | ListBatchCallsResponse403 | ListBatchCallsResponse429 | ListBatchCallsResponse500 | list[BatchCall]]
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
    ListBatchCallsResponse401
    | ListBatchCallsResponse403
    | ListBatchCallsResponse429
    | ListBatchCallsResponse500
    | list[BatchCall]
    | None
):
    """List batch calls

     Returns all batch calls in the organization sorted by last updated.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListBatchCallsResponse401 | ListBatchCallsResponse403 | ListBatchCallsResponse429 | ListBatchCallsResponse500 | list[BatchCall]
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[
    ListBatchCallsResponse401
    | ListBatchCallsResponse403
    | ListBatchCallsResponse429
    | ListBatchCallsResponse500
    | list[BatchCall]
]:
    """List batch calls

     Returns all batch calls in the organization sorted by last updated.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListBatchCallsResponse401 | ListBatchCallsResponse403 | ListBatchCallsResponse429 | ListBatchCallsResponse500 | list[BatchCall]]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> (
    ListBatchCallsResponse401
    | ListBatchCallsResponse403
    | ListBatchCallsResponse429
    | ListBatchCallsResponse500
    | list[BatchCall]
    | None
):
    """List batch calls

     Returns all batch calls in the organization sorted by last updated.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListBatchCallsResponse401 | ListBatchCallsResponse403 | ListBatchCallsResponse429 | ListBatchCallsResponse500 | list[BatchCall]
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
