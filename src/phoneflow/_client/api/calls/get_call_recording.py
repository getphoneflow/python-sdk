from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_call_recording_response_400 import (
    GetCallRecordingResponse400,
)
from ...models.get_call_recording_response_401 import (
    GetCallRecordingResponse401,
)
from ...models.get_call_recording_response_403 import (
    GetCallRecordingResponse403,
)
from ...models.get_call_recording_response_404 import (
    GetCallRecordingResponse404,
)
from ...models.get_call_recording_response_429 import (
    GetCallRecordingResponse429,
)
from ...models.get_call_recording_response_500 import (
    GetCallRecordingResponse500,
)
from ...types import File, FileTypes
from io import BytesIO
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/calls/{id}/recording".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    File
    | GetCallRecordingResponse400
    | GetCallRecordingResponse401
    | GetCallRecordingResponse403
    | GetCallRecordingResponse404
    | GetCallRecordingResponse429
    | GetCallRecordingResponse500
    | None
):
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.content))

        return response_200

    if response.status_code == 400:
        response_400 = GetCallRecordingResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetCallRecordingResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetCallRecordingResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetCallRecordingResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = GetCallRecordingResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetCallRecordingResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    File
    | GetCallRecordingResponse400
    | GetCallRecordingResponse401
    | GetCallRecordingResponse403
    | GetCallRecordingResponse404
    | GetCallRecordingResponse429
    | GetCallRecordingResponse500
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
    File
    | GetCallRecordingResponse400
    | GetCallRecordingResponse401
    | GetCallRecordingResponse403
    | GetCallRecordingResponse404
    | GetCallRecordingResponse429
    | GetCallRecordingResponse500
]:
    """Download a call recording

     Returns the MP4 audio recording of the call.

    Args:
        id (UUID):  Example: 9a1c5e7b-2d4f-4b8a-8e6c-3f0d2a7b9c14.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File | GetCallRecordingResponse400 | GetCallRecordingResponse401 | GetCallRecordingResponse403 | GetCallRecordingResponse404 | GetCallRecordingResponse429 | GetCallRecordingResponse500]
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
    File
    | GetCallRecordingResponse400
    | GetCallRecordingResponse401
    | GetCallRecordingResponse403
    | GetCallRecordingResponse404
    | GetCallRecordingResponse429
    | GetCallRecordingResponse500
    | None
):
    """Download a call recording

     Returns the MP4 audio recording of the call.

    Args:
        id (UUID):  Example: 9a1c5e7b-2d4f-4b8a-8e6c-3f0d2a7b9c14.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File | GetCallRecordingResponse400 | GetCallRecordingResponse401 | GetCallRecordingResponse403 | GetCallRecordingResponse404 | GetCallRecordingResponse429 | GetCallRecordingResponse500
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
    File
    | GetCallRecordingResponse400
    | GetCallRecordingResponse401
    | GetCallRecordingResponse403
    | GetCallRecordingResponse404
    | GetCallRecordingResponse429
    | GetCallRecordingResponse500
]:
    """Download a call recording

     Returns the MP4 audio recording of the call.

    Args:
        id (UUID):  Example: 9a1c5e7b-2d4f-4b8a-8e6c-3f0d2a7b9c14.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File | GetCallRecordingResponse400 | GetCallRecordingResponse401 | GetCallRecordingResponse403 | GetCallRecordingResponse404 | GetCallRecordingResponse429 | GetCallRecordingResponse500]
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
    File
    | GetCallRecordingResponse400
    | GetCallRecordingResponse401
    | GetCallRecordingResponse403
    | GetCallRecordingResponse404
    | GetCallRecordingResponse429
    | GetCallRecordingResponse500
    | None
):
    """Download a call recording

     Returns the MP4 audio recording of the call.

    Args:
        id (UUID):  Example: 9a1c5e7b-2d4f-4b8a-8e6c-3f0d2a7b9c14.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File | GetCallRecordingResponse400 | GetCallRecordingResponse401 | GetCallRecordingResponse403 | GetCallRecordingResponse404 | GetCallRecordingResponse429 | GetCallRecordingResponse500
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
