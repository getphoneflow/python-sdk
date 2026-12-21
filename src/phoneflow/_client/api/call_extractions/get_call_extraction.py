from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.call_extraction import CallExtraction
from ...models.get_call_extraction_response_400 import (
    GetCallExtractionResponse400,
)
from ...models.get_call_extraction_response_401 import (
    GetCallExtractionResponse401,
)
from ...models.get_call_extraction_response_403 import (
    GetCallExtractionResponse403,
)
from ...models.get_call_extraction_response_404 import (
    GetCallExtractionResponse404,
)
from ...models.get_call_extraction_response_429 import (
    GetCallExtractionResponse429,
)
from ...models.get_call_extraction_response_500 import (
    GetCallExtractionResponse500,
)
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/call-extractions/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    CallExtraction
    | GetCallExtractionResponse400
    | GetCallExtractionResponse401
    | GetCallExtractionResponse403
    | GetCallExtractionResponse404
    | GetCallExtractionResponse429
    | GetCallExtractionResponse500
    | None
):
    if response.status_code == 200:
        response_200 = CallExtraction.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetCallExtractionResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetCallExtractionResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetCallExtractionResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetCallExtractionResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = GetCallExtractionResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetCallExtractionResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    CallExtraction
    | GetCallExtractionResponse400
    | GetCallExtractionResponse401
    | GetCallExtractionResponse403
    | GetCallExtractionResponse404
    | GetCallExtractionResponse429
    | GetCallExtractionResponse500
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
    CallExtraction
    | GetCallExtractionResponse400
    | GetCallExtractionResponse401
    | GetCallExtractionResponse403
    | GetCallExtractionResponse404
    | GetCallExtractionResponse429
    | GetCallExtractionResponse500
]:
    """Get a call extraction

     Returns the call extraction.

    Args:
        id (UUID):  Example: 5b1e9d3f-7a2c-4f8e-a6d0-9c3b7e1f5a28.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CallExtraction | GetCallExtractionResponse400 | GetCallExtractionResponse401 | GetCallExtractionResponse403 | GetCallExtractionResponse404 | GetCallExtractionResponse429 | GetCallExtractionResponse500]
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
    CallExtraction
    | GetCallExtractionResponse400
    | GetCallExtractionResponse401
    | GetCallExtractionResponse403
    | GetCallExtractionResponse404
    | GetCallExtractionResponse429
    | GetCallExtractionResponse500
    | None
):
    """Get a call extraction

     Returns the call extraction.

    Args:
        id (UUID):  Example: 5b1e9d3f-7a2c-4f8e-a6d0-9c3b7e1f5a28.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CallExtraction | GetCallExtractionResponse400 | GetCallExtractionResponse401 | GetCallExtractionResponse403 | GetCallExtractionResponse404 | GetCallExtractionResponse429 | GetCallExtractionResponse500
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
    CallExtraction
    | GetCallExtractionResponse400
    | GetCallExtractionResponse401
    | GetCallExtractionResponse403
    | GetCallExtractionResponse404
    | GetCallExtractionResponse429
    | GetCallExtractionResponse500
]:
    """Get a call extraction

     Returns the call extraction.

    Args:
        id (UUID):  Example: 5b1e9d3f-7a2c-4f8e-a6d0-9c3b7e1f5a28.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CallExtraction | GetCallExtractionResponse400 | GetCallExtractionResponse401 | GetCallExtractionResponse403 | GetCallExtractionResponse404 | GetCallExtractionResponse429 | GetCallExtractionResponse500]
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
    CallExtraction
    | GetCallExtractionResponse400
    | GetCallExtractionResponse401
    | GetCallExtractionResponse403
    | GetCallExtractionResponse404
    | GetCallExtractionResponse429
    | GetCallExtractionResponse500
    | None
):
    """Get a call extraction

     Returns the call extraction.

    Args:
        id (UUID):  Example: 5b1e9d3f-7a2c-4f8e-a6d0-9c3b7e1f5a28.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CallExtraction | GetCallExtractionResponse400 | GetCallExtractionResponse401 | GetCallExtractionResponse403 | GetCallExtractionResponse404 | GetCallExtractionResponse429 | GetCallExtractionResponse500
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
