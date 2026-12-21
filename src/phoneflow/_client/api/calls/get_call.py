from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.call_detail import CallDetail
from ...models.get_call_response_400 import GetCallResponse400
from ...models.get_call_response_401 import GetCallResponse401
from ...models.get_call_response_403 import GetCallResponse403
from ...models.get_call_response_404 import GetCallResponse404
from ...models.get_call_response_429 import GetCallResponse429
from ...models.get_call_response_500 import GetCallResponse500
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/calls/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    CallDetail
    | GetCallResponse400
    | GetCallResponse401
    | GetCallResponse403
    | GetCallResponse404
    | GetCallResponse429
    | GetCallResponse500
    | None
):
    if response.status_code == 200:
        response_200 = CallDetail.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetCallResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetCallResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetCallResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetCallResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = GetCallResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetCallResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    CallDetail
    | GetCallResponse400
    | GetCallResponse401
    | GetCallResponse403
    | GetCallResponse404
    | GetCallResponse429
    | GetCallResponse500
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
    CallDetail
    | GetCallResponse400
    | GetCallResponse401
    | GetCallResponse403
    | GetCallResponse404
    | GetCallResponse429
    | GetCallResponse500
]:
    """Get a call

     Returns the call with its transcript and extraction results.

    Args:
        id (UUID):  Example: 9a1c5e7b-2d4f-4b8a-8e6c-3f0d2a7b9c14.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CallDetail | GetCallResponse400 | GetCallResponse401 | GetCallResponse403 | GetCallResponse404 | GetCallResponse429 | GetCallResponse500]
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
    CallDetail
    | GetCallResponse400
    | GetCallResponse401
    | GetCallResponse403
    | GetCallResponse404
    | GetCallResponse429
    | GetCallResponse500
    | None
):
    """Get a call

     Returns the call with its transcript and extraction results.

    Args:
        id (UUID):  Example: 9a1c5e7b-2d4f-4b8a-8e6c-3f0d2a7b9c14.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CallDetail | GetCallResponse400 | GetCallResponse401 | GetCallResponse403 | GetCallResponse404 | GetCallResponse429 | GetCallResponse500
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
    CallDetail
    | GetCallResponse400
    | GetCallResponse401
    | GetCallResponse403
    | GetCallResponse404
    | GetCallResponse429
    | GetCallResponse500
]:
    """Get a call

     Returns the call with its transcript and extraction results.

    Args:
        id (UUID):  Example: 9a1c5e7b-2d4f-4b8a-8e6c-3f0d2a7b9c14.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CallDetail | GetCallResponse400 | GetCallResponse401 | GetCallResponse403 | GetCallResponse404 | GetCallResponse429 | GetCallResponse500]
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
    CallDetail
    | GetCallResponse400
    | GetCallResponse401
    | GetCallResponse403
    | GetCallResponse404
    | GetCallResponse429
    | GetCallResponse500
    | None
):
    """Get a call

     Returns the call with its transcript and extraction results.

    Args:
        id (UUID):  Example: 9a1c5e7b-2d4f-4b8a-8e6c-3f0d2a7b9c14.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CallDetail | GetCallResponse400 | GetCallResponse401 | GetCallResponse403 | GetCallResponse404 | GetCallResponse429 | GetCallResponse500
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
