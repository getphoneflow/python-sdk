from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.call_extraction import CallExtraction
from ...models.create_call_extraction_body import CreateCallExtractionBody
from ...models.create_call_extraction_response_400 import (
    CreateCallExtractionResponse400,
)
from ...models.create_call_extraction_response_401 import (
    CreateCallExtractionResponse401,
)
from ...models.create_call_extraction_response_403 import (
    CreateCallExtractionResponse403,
)
from ...models.create_call_extraction_response_404 import (
    CreateCallExtractionResponse404,
)
from ...models.create_call_extraction_response_429 import (
    CreateCallExtractionResponse429,
)
from ...models.create_call_extraction_response_500 import (
    CreateCallExtractionResponse500,
)
from typing import cast


def _get_kwargs(
    *,
    body: CreateCallExtractionBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/call-extractions",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    CallExtraction
    | CreateCallExtractionResponse400
    | CreateCallExtractionResponse401
    | CreateCallExtractionResponse403
    | CreateCallExtractionResponse404
    | CreateCallExtractionResponse429
    | CreateCallExtractionResponse500
    | None
):
    if response.status_code == 201:
        response_201 = CallExtraction.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = CreateCallExtractionResponse400.from_dict(
            response.json()
        )

        return response_400

    if response.status_code == 401:
        response_401 = CreateCallExtractionResponse401.from_dict(
            response.json()
        )

        return response_401

    if response.status_code == 403:
        response_403 = CreateCallExtractionResponse403.from_dict(
            response.json()
        )

        return response_403

    if response.status_code == 404:
        response_404 = CreateCallExtractionResponse404.from_dict(
            response.json()
        )

        return response_404

    if response.status_code == 429:
        response_429 = CreateCallExtractionResponse429.from_dict(
            response.json()
        )

        return response_429

    if response.status_code == 500:
        response_500 = CreateCallExtractionResponse500.from_dict(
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
    | CreateCallExtractionResponse400
    | CreateCallExtractionResponse401
    | CreateCallExtractionResponse403
    | CreateCallExtractionResponse404
    | CreateCallExtractionResponse429
    | CreateCallExtractionResponse500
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
    body: CreateCallExtractionBody,
) -> Response[
    CallExtraction
    | CreateCallExtractionResponse400
    | CreateCallExtractionResponse401
    | CreateCallExtractionResponse403
    | CreateCallExtractionResponse404
    | CreateCallExtractionResponse429
    | CreateCallExtractionResponse500
]:
    """Create a call extraction

     Creates a call extraction that runs on the completed calls of the given agents.

    Args:
        body (CreateCallExtractionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CallExtraction | CreateCallExtractionResponse400 | CreateCallExtractionResponse401 | CreateCallExtractionResponse403 | CreateCallExtractionResponse404 | CreateCallExtractionResponse429 | CreateCallExtractionResponse500]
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
    body: CreateCallExtractionBody,
) -> (
    CallExtraction
    | CreateCallExtractionResponse400
    | CreateCallExtractionResponse401
    | CreateCallExtractionResponse403
    | CreateCallExtractionResponse404
    | CreateCallExtractionResponse429
    | CreateCallExtractionResponse500
    | None
):
    """Create a call extraction

     Creates a call extraction that runs on the completed calls of the given agents.

    Args:
        body (CreateCallExtractionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CallExtraction | CreateCallExtractionResponse400 | CreateCallExtractionResponse401 | CreateCallExtractionResponse403 | CreateCallExtractionResponse404 | CreateCallExtractionResponse429 | CreateCallExtractionResponse500
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateCallExtractionBody,
) -> Response[
    CallExtraction
    | CreateCallExtractionResponse400
    | CreateCallExtractionResponse401
    | CreateCallExtractionResponse403
    | CreateCallExtractionResponse404
    | CreateCallExtractionResponse429
    | CreateCallExtractionResponse500
]:
    """Create a call extraction

     Creates a call extraction that runs on the completed calls of the given agents.

    Args:
        body (CreateCallExtractionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CallExtraction | CreateCallExtractionResponse400 | CreateCallExtractionResponse401 | CreateCallExtractionResponse403 | CreateCallExtractionResponse404 | CreateCallExtractionResponse429 | CreateCallExtractionResponse500]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateCallExtractionBody,
) -> (
    CallExtraction
    | CreateCallExtractionResponse400
    | CreateCallExtractionResponse401
    | CreateCallExtractionResponse403
    | CreateCallExtractionResponse404
    | CreateCallExtractionResponse429
    | CreateCallExtractionResponse500
    | None
):
    """Create a call extraction

     Creates a call extraction that runs on the completed calls of the given agents.

    Args:
        body (CreateCallExtractionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CallExtraction | CreateCallExtractionResponse400 | CreateCallExtractionResponse401 | CreateCallExtractionResponse403 | CreateCallExtractionResponse404 | CreateCallExtractionResponse429 | CreateCallExtractionResponse500
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
