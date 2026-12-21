from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_phone_number_body import CreatePhoneNumberBody
from ...models.create_phone_number_response_400 import (
    CreatePhoneNumberResponse400,
)
from ...models.create_phone_number_response_401 import (
    CreatePhoneNumberResponse401,
)
from ...models.create_phone_number_response_403 import (
    CreatePhoneNumberResponse403,
)
from ...models.create_phone_number_response_404 import (
    CreatePhoneNumberResponse404,
)
from ...models.create_phone_number_response_409 import (
    CreatePhoneNumberResponse409,
)
from ...models.create_phone_number_response_429 import (
    CreatePhoneNumberResponse429,
)
from ...models.create_phone_number_response_500 import (
    CreatePhoneNumberResponse500,
)
from ...models.create_phone_number_response_502 import (
    CreatePhoneNumberResponse502,
)
from ...models.phone_number import PhoneNumber
from typing import cast


def _get_kwargs(
    *,
    body: CreatePhoneNumberBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/phone-numbers",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    CreatePhoneNumberResponse400
    | CreatePhoneNumberResponse401
    | CreatePhoneNumberResponse403
    | CreatePhoneNumberResponse404
    | CreatePhoneNumberResponse409
    | CreatePhoneNumberResponse429
    | CreatePhoneNumberResponse500
    | CreatePhoneNumberResponse502
    | PhoneNumber
    | None
):
    if response.status_code == 201:
        response_201 = PhoneNumber.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = CreatePhoneNumberResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = CreatePhoneNumberResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = CreatePhoneNumberResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = CreatePhoneNumberResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = CreatePhoneNumberResponse409.from_dict(response.json())

        return response_409

    if response.status_code == 429:
        response_429 = CreatePhoneNumberResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = CreatePhoneNumberResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = CreatePhoneNumberResponse502.from_dict(response.json())

        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    CreatePhoneNumberResponse400
    | CreatePhoneNumberResponse401
    | CreatePhoneNumberResponse403
    | CreatePhoneNumberResponse404
    | CreatePhoneNumberResponse409
    | CreatePhoneNumberResponse429
    | CreatePhoneNumberResponse500
    | CreatePhoneNumberResponse502
    | PhoneNumber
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
    body: CreatePhoneNumberBody,
) -> Response[
    CreatePhoneNumberResponse400
    | CreatePhoneNumberResponse401
    | CreatePhoneNumberResponse403
    | CreatePhoneNumberResponse404
    | CreatePhoneNumberResponse409
    | CreatePhoneNumberResponse429
    | CreatePhoneNumberResponse500
    | CreatePhoneNumberResponse502
    | PhoneNumber
]:
    """Add a phone number

     Adds a phone number from your SIP provider. The agent in `agentId` answers its inbound calls.

    Args:
        body (CreatePhoneNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatePhoneNumberResponse400 | CreatePhoneNumberResponse401 | CreatePhoneNumberResponse403 | CreatePhoneNumberResponse404 | CreatePhoneNumberResponse409 | CreatePhoneNumberResponse429 | CreatePhoneNumberResponse500 | CreatePhoneNumberResponse502 | PhoneNumber]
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
    body: CreatePhoneNumberBody,
) -> (
    CreatePhoneNumberResponse400
    | CreatePhoneNumberResponse401
    | CreatePhoneNumberResponse403
    | CreatePhoneNumberResponse404
    | CreatePhoneNumberResponse409
    | CreatePhoneNumberResponse429
    | CreatePhoneNumberResponse500
    | CreatePhoneNumberResponse502
    | PhoneNumber
    | None
):
    """Add a phone number

     Adds a phone number from your SIP provider. The agent in `agentId` answers its inbound calls.

    Args:
        body (CreatePhoneNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatePhoneNumberResponse400 | CreatePhoneNumberResponse401 | CreatePhoneNumberResponse403 | CreatePhoneNumberResponse404 | CreatePhoneNumberResponse409 | CreatePhoneNumberResponse429 | CreatePhoneNumberResponse500 | CreatePhoneNumberResponse502 | PhoneNumber
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreatePhoneNumberBody,
) -> Response[
    CreatePhoneNumberResponse400
    | CreatePhoneNumberResponse401
    | CreatePhoneNumberResponse403
    | CreatePhoneNumberResponse404
    | CreatePhoneNumberResponse409
    | CreatePhoneNumberResponse429
    | CreatePhoneNumberResponse500
    | CreatePhoneNumberResponse502
    | PhoneNumber
]:
    """Add a phone number

     Adds a phone number from your SIP provider. The agent in `agentId` answers its inbound calls.

    Args:
        body (CreatePhoneNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatePhoneNumberResponse400 | CreatePhoneNumberResponse401 | CreatePhoneNumberResponse403 | CreatePhoneNumberResponse404 | CreatePhoneNumberResponse409 | CreatePhoneNumberResponse429 | CreatePhoneNumberResponse500 | CreatePhoneNumberResponse502 | PhoneNumber]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreatePhoneNumberBody,
) -> (
    CreatePhoneNumberResponse400
    | CreatePhoneNumberResponse401
    | CreatePhoneNumberResponse403
    | CreatePhoneNumberResponse404
    | CreatePhoneNumberResponse409
    | CreatePhoneNumberResponse429
    | CreatePhoneNumberResponse500
    | CreatePhoneNumberResponse502
    | PhoneNumber
    | None
):
    """Add a phone number

     Adds a phone number from your SIP provider. The agent in `agentId` answers its inbound calls.

    Args:
        body (CreatePhoneNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatePhoneNumberResponse400 | CreatePhoneNumberResponse401 | CreatePhoneNumberResponse403 | CreatePhoneNumberResponse404 | CreatePhoneNumberResponse409 | CreatePhoneNumberResponse429 | CreatePhoneNumberResponse500 | CreatePhoneNumberResponse502 | PhoneNumber
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
