from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.call_extraction import CallExtraction
from ...models.update_call_extraction_body import UpdateCallExtractionBody
from ...models.update_call_extraction_response_400 import (
    UpdateCallExtractionResponse400,
)
from ...models.update_call_extraction_response_401 import (
    UpdateCallExtractionResponse401,
)
from ...models.update_call_extraction_response_403 import (
    UpdateCallExtractionResponse403,
)
from ...models.update_call_extraction_response_404 import (
    UpdateCallExtractionResponse404,
)
from ...models.update_call_extraction_response_429 import (
    UpdateCallExtractionResponse429,
)
from ...models.update_call_extraction_response_500 import (
    UpdateCallExtractionResponse500,
)
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
    *,
    body: UpdateCallExtractionBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/call-extractions/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    CallExtraction
    | UpdateCallExtractionResponse400
    | UpdateCallExtractionResponse401
    | UpdateCallExtractionResponse403
    | UpdateCallExtractionResponse404
    | UpdateCallExtractionResponse429
    | UpdateCallExtractionResponse500
    | None
):
    if response.status_code == 200:
        response_200 = CallExtraction.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = UpdateCallExtractionResponse400.from_dict(
            response.json()
        )

        return response_400

    if response.status_code == 401:
        response_401 = UpdateCallExtractionResponse401.from_dict(
            response.json()
        )

        return response_401

    if response.status_code == 403:
        response_403 = UpdateCallExtractionResponse403.from_dict(
            response.json()
        )

        return response_403

    if response.status_code == 404:
        response_404 = UpdateCallExtractionResponse404.from_dict(
            response.json()
        )

        return response_404

    if response.status_code == 429:
        response_429 = UpdateCallExtractionResponse429.from_dict(
            response.json()
        )

        return response_429

    if response.status_code == 500:
        response_500 = UpdateCallExtractionResponse500.from_dict(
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
    CallExtraction
    | UpdateCallExtractionResponse400
    | UpdateCallExtractionResponse401
    | UpdateCallExtractionResponse403
    | UpdateCallExtractionResponse404
    | UpdateCallExtractionResponse429
    | UpdateCallExtractionResponse500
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
    body: UpdateCallExtractionBody,
) -> Response[
    CallExtraction
    | UpdateCallExtractionResponse400
    | UpdateCallExtractionResponse401
    | UpdateCallExtractionResponse403
    | UpdateCallExtractionResponse404
    | UpdateCallExtractionResponse429
    | UpdateCallExtractionResponse500
]:
    """Replace a call extraction

     Replaces every field of the call extraction, including its agents.

    Args:
        id (UUID):  Example: 5b1e9d3f-7a2c-4f8e-a6d0-9c3b7e1f5a28.
        body (UpdateCallExtractionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CallExtraction | UpdateCallExtractionResponse400 | UpdateCallExtractionResponse401 | UpdateCallExtractionResponse403 | UpdateCallExtractionResponse404 | UpdateCallExtractionResponse429 | UpdateCallExtractionResponse500]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateCallExtractionBody,
) -> (
    CallExtraction
    | UpdateCallExtractionResponse400
    | UpdateCallExtractionResponse401
    | UpdateCallExtractionResponse403
    | UpdateCallExtractionResponse404
    | UpdateCallExtractionResponse429
    | UpdateCallExtractionResponse500
    | None
):
    """Replace a call extraction

     Replaces every field of the call extraction, including its agents.

    Args:
        id (UUID):  Example: 5b1e9d3f-7a2c-4f8e-a6d0-9c3b7e1f5a28.
        body (UpdateCallExtractionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CallExtraction | UpdateCallExtractionResponse400 | UpdateCallExtractionResponse401 | UpdateCallExtractionResponse403 | UpdateCallExtractionResponse404 | UpdateCallExtractionResponse429 | UpdateCallExtractionResponse500
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateCallExtractionBody,
) -> Response[
    CallExtraction
    | UpdateCallExtractionResponse400
    | UpdateCallExtractionResponse401
    | UpdateCallExtractionResponse403
    | UpdateCallExtractionResponse404
    | UpdateCallExtractionResponse429
    | UpdateCallExtractionResponse500
]:
    """Replace a call extraction

     Replaces every field of the call extraction, including its agents.

    Args:
        id (UUID):  Example: 5b1e9d3f-7a2c-4f8e-a6d0-9c3b7e1f5a28.
        body (UpdateCallExtractionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CallExtraction | UpdateCallExtractionResponse400 | UpdateCallExtractionResponse401 | UpdateCallExtractionResponse403 | UpdateCallExtractionResponse404 | UpdateCallExtractionResponse429 | UpdateCallExtractionResponse500]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateCallExtractionBody,
) -> (
    CallExtraction
    | UpdateCallExtractionResponse400
    | UpdateCallExtractionResponse401
    | UpdateCallExtractionResponse403
    | UpdateCallExtractionResponse404
    | UpdateCallExtractionResponse429
    | UpdateCallExtractionResponse500
    | None
):
    """Replace a call extraction

     Replaces every field of the call extraction, including its agents.

    Args:
        id (UUID):  Example: 5b1e9d3f-7a2c-4f8e-a6d0-9c3b7e1f5a28.
        body (UpdateCallExtractionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CallExtraction | UpdateCallExtractionResponse400 | UpdateCallExtractionResponse401 | UpdateCallExtractionResponse403 | UpdateCallExtractionResponse404 | UpdateCallExtractionResponse429 | UpdateCallExtractionResponse500
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
