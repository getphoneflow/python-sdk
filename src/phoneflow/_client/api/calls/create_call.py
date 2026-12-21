from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_call_body import CreateCallBody
from ...models.create_call_response import CreateCallResponse
from ...models.create_call_response_400 import CreateCallResponse400
from ...models.create_call_response_401 import CreateCallResponse401
from ...models.create_call_response_402 import CreateCallResponse402
from ...models.create_call_response_403 import CreateCallResponse403
from ...models.create_call_response_404 import CreateCallResponse404
from ...models.create_call_response_422 import CreateCallResponse422
from ...models.create_call_response_429 import CreateCallResponse429
from ...models.create_call_response_500 import CreateCallResponse500
from typing import cast


def _get_kwargs(
    *,
    body: CreateCallBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/calls",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    CreateCallResponse
    | CreateCallResponse400
    | CreateCallResponse401
    | CreateCallResponse402
    | CreateCallResponse403
    | CreateCallResponse404
    | CreateCallResponse422
    | CreateCallResponse429
    | CreateCallResponse500
    | None
):
    if response.status_code == 202:
        response_202 = CreateCallResponse.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = CreateCallResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = CreateCallResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = CreateCallResponse402.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = CreateCallResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = CreateCallResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = CreateCallResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = CreateCallResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = CreateCallResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    CreateCallResponse
    | CreateCallResponse400
    | CreateCallResponse401
    | CreateCallResponse402
    | CreateCallResponse403
    | CreateCallResponse404
    | CreateCallResponse422
    | CreateCallResponse429
    | CreateCallResponse500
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
    body: CreateCallBody,
) -> Response[
    CreateCallResponse
    | CreateCallResponse400
    | CreateCallResponse401
    | CreateCallResponse402
    | CreateCallResponse403
    | CreateCallResponse404
    | CreateCallResponse422
    | CreateCallResponse429
    | CreateCallResponse500
]:
    """Place an outbound call

     Places an outbound call from a phone number of the organization, talking with the agent when the
    callee answers.

    Args:
        body (CreateCallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateCallResponse | CreateCallResponse400 | CreateCallResponse401 | CreateCallResponse402 | CreateCallResponse403 | CreateCallResponse404 | CreateCallResponse422 | CreateCallResponse429 | CreateCallResponse500]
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
    body: CreateCallBody,
) -> (
    CreateCallResponse
    | CreateCallResponse400
    | CreateCallResponse401
    | CreateCallResponse402
    | CreateCallResponse403
    | CreateCallResponse404
    | CreateCallResponse422
    | CreateCallResponse429
    | CreateCallResponse500
    | None
):
    """Place an outbound call

     Places an outbound call from a phone number of the organization, talking with the agent when the
    callee answers.

    Args:
        body (CreateCallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateCallResponse | CreateCallResponse400 | CreateCallResponse401 | CreateCallResponse402 | CreateCallResponse403 | CreateCallResponse404 | CreateCallResponse422 | CreateCallResponse429 | CreateCallResponse500
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateCallBody,
) -> Response[
    CreateCallResponse
    | CreateCallResponse400
    | CreateCallResponse401
    | CreateCallResponse402
    | CreateCallResponse403
    | CreateCallResponse404
    | CreateCallResponse422
    | CreateCallResponse429
    | CreateCallResponse500
]:
    """Place an outbound call

     Places an outbound call from a phone number of the organization, talking with the agent when the
    callee answers.

    Args:
        body (CreateCallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateCallResponse | CreateCallResponse400 | CreateCallResponse401 | CreateCallResponse402 | CreateCallResponse403 | CreateCallResponse404 | CreateCallResponse422 | CreateCallResponse429 | CreateCallResponse500]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateCallBody,
) -> (
    CreateCallResponse
    | CreateCallResponse400
    | CreateCallResponse401
    | CreateCallResponse402
    | CreateCallResponse403
    | CreateCallResponse404
    | CreateCallResponse422
    | CreateCallResponse429
    | CreateCallResponse500
    | None
):
    """Place an outbound call

     Places an outbound call from a phone number of the organization, talking with the agent when the
    callee answers.

    Args:
        body (CreateCallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateCallResponse | CreateCallResponse400 | CreateCallResponse401 | CreateCallResponse402 | CreateCallResponse403 | CreateCallResponse404 | CreateCallResponse422 | CreateCallResponse429 | CreateCallResponse500
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
