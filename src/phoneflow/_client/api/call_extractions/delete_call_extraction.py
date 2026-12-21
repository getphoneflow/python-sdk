from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_call_extraction_response_200 import (
    DeleteCallExtractionResponse200,
)
from ...models.delete_call_extraction_response_400 import (
    DeleteCallExtractionResponse400,
)
from ...models.delete_call_extraction_response_401 import (
    DeleteCallExtractionResponse401,
)
from ...models.delete_call_extraction_response_403 import (
    DeleteCallExtractionResponse403,
)
from ...models.delete_call_extraction_response_404 import (
    DeleteCallExtractionResponse404,
)
from ...models.delete_call_extraction_response_429 import (
    DeleteCallExtractionResponse429,
)
from ...models.delete_call_extraction_response_500 import (
    DeleteCallExtractionResponse500,
)
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/call-extractions/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    DeleteCallExtractionResponse200
    | DeleteCallExtractionResponse400
    | DeleteCallExtractionResponse401
    | DeleteCallExtractionResponse403
    | DeleteCallExtractionResponse404
    | DeleteCallExtractionResponse429
    | DeleteCallExtractionResponse500
    | None
):
    if response.status_code == 200:
        response_200 = DeleteCallExtractionResponse200.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = DeleteCallExtractionResponse400.from_dict(
            response.json()
        )

        return response_400

    if response.status_code == 401:
        response_401 = DeleteCallExtractionResponse401.from_dict(
            response.json()
        )

        return response_401

    if response.status_code == 403:
        response_403 = DeleteCallExtractionResponse403.from_dict(
            response.json()
        )

        return response_403

    if response.status_code == 404:
        response_404 = DeleteCallExtractionResponse404.from_dict(
            response.json()
        )

        return response_404

    if response.status_code == 429:
        response_429 = DeleteCallExtractionResponse429.from_dict(
            response.json()
        )

        return response_429

    if response.status_code == 500:
        response_500 = DeleteCallExtractionResponse500.from_dict(
            response.json()
        )

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    DeleteCallExtractionResponse200
    | DeleteCallExtractionResponse400
    | DeleteCallExtractionResponse401
    | DeleteCallExtractionResponse403
    | DeleteCallExtractionResponse404
    | DeleteCallExtractionResponse429
    | DeleteCallExtractionResponse500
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
    DeleteCallExtractionResponse200
    | DeleteCallExtractionResponse400
    | DeleteCallExtractionResponse401
    | DeleteCallExtractionResponse403
    | DeleteCallExtractionResponse404
    | DeleteCallExtractionResponse429
    | DeleteCallExtractionResponse500
]:
    """Delete a call extraction

     Deletes the call extraction.

    Args:
        id (UUID):  Example: 5b1e9d3f-7a2c-4f8e-a6d0-9c3b7e1f5a28.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteCallExtractionResponse200 | DeleteCallExtractionResponse400 | DeleteCallExtractionResponse401 | DeleteCallExtractionResponse403 | DeleteCallExtractionResponse404 | DeleteCallExtractionResponse429 | DeleteCallExtractionResponse500]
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
    DeleteCallExtractionResponse200
    | DeleteCallExtractionResponse400
    | DeleteCallExtractionResponse401
    | DeleteCallExtractionResponse403
    | DeleteCallExtractionResponse404
    | DeleteCallExtractionResponse429
    | DeleteCallExtractionResponse500
    | None
):
    """Delete a call extraction

     Deletes the call extraction.

    Args:
        id (UUID):  Example: 5b1e9d3f-7a2c-4f8e-a6d0-9c3b7e1f5a28.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteCallExtractionResponse200 | DeleteCallExtractionResponse400 | DeleteCallExtractionResponse401 | DeleteCallExtractionResponse403 | DeleteCallExtractionResponse404 | DeleteCallExtractionResponse429 | DeleteCallExtractionResponse500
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
    DeleteCallExtractionResponse200
    | DeleteCallExtractionResponse400
    | DeleteCallExtractionResponse401
    | DeleteCallExtractionResponse403
    | DeleteCallExtractionResponse404
    | DeleteCallExtractionResponse429
    | DeleteCallExtractionResponse500
]:
    """Delete a call extraction

     Deletes the call extraction.

    Args:
        id (UUID):  Example: 5b1e9d3f-7a2c-4f8e-a6d0-9c3b7e1f5a28.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteCallExtractionResponse200 | DeleteCallExtractionResponse400 | DeleteCallExtractionResponse401 | DeleteCallExtractionResponse403 | DeleteCallExtractionResponse404 | DeleteCallExtractionResponse429 | DeleteCallExtractionResponse500]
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
    DeleteCallExtractionResponse200
    | DeleteCallExtractionResponse400
    | DeleteCallExtractionResponse401
    | DeleteCallExtractionResponse403
    | DeleteCallExtractionResponse404
    | DeleteCallExtractionResponse429
    | DeleteCallExtractionResponse500
    | None
):
    """Delete a call extraction

     Deletes the call extraction.

    Args:
        id (UUID):  Example: 5b1e9d3f-7a2c-4f8e-a6d0-9c3b7e1f5a28.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteCallExtractionResponse200 | DeleteCallExtractionResponse400 | DeleteCallExtractionResponse401 | DeleteCallExtractionResponse403 | DeleteCallExtractionResponse404 | DeleteCallExtractionResponse429 | DeleteCallExtractionResponse500
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
