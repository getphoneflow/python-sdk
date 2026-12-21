from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_phone_number_response_400 import GetPhoneNumberResponse400
from ...models.get_phone_number_response_401 import GetPhoneNumberResponse401
from ...models.get_phone_number_response_403 import GetPhoneNumberResponse403
from ...models.get_phone_number_response_404 import GetPhoneNumberResponse404
from ...models.get_phone_number_response_429 import GetPhoneNumberResponse429
from ...models.get_phone_number_response_500 import GetPhoneNumberResponse500
from ...models.phone_number import PhoneNumber
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/phone-numbers/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    GetPhoneNumberResponse400
    | GetPhoneNumberResponse401
    | GetPhoneNumberResponse403
    | GetPhoneNumberResponse404
    | GetPhoneNumberResponse429
    | GetPhoneNumberResponse500
    | PhoneNumber
    | None
):
    if response.status_code == 200:
        response_200 = PhoneNumber.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetPhoneNumberResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetPhoneNumberResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetPhoneNumberResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetPhoneNumberResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = GetPhoneNumberResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetPhoneNumberResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    GetPhoneNumberResponse400
    | GetPhoneNumberResponse401
    | GetPhoneNumberResponse403
    | GetPhoneNumberResponse404
    | GetPhoneNumberResponse429
    | GetPhoneNumberResponse500
    | PhoneNumber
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
    GetPhoneNumberResponse400
    | GetPhoneNumberResponse401
    | GetPhoneNumberResponse403
    | GetPhoneNumberResponse404
    | GetPhoneNumberResponse429
    | GetPhoneNumberResponse500
    | PhoneNumber
]:
    """Get a phone number

     Returns the phone number.

    Args:
        id (UUID):  Example: 2d7f9b3c-6a1e-4c8d-9f2b-5e0a7c3d1b46.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetPhoneNumberResponse400 | GetPhoneNumberResponse401 | GetPhoneNumberResponse403 | GetPhoneNumberResponse404 | GetPhoneNumberResponse429 | GetPhoneNumberResponse500 | PhoneNumber]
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
    GetPhoneNumberResponse400
    | GetPhoneNumberResponse401
    | GetPhoneNumberResponse403
    | GetPhoneNumberResponse404
    | GetPhoneNumberResponse429
    | GetPhoneNumberResponse500
    | PhoneNumber
    | None
):
    """Get a phone number

     Returns the phone number.

    Args:
        id (UUID):  Example: 2d7f9b3c-6a1e-4c8d-9f2b-5e0a7c3d1b46.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetPhoneNumberResponse400 | GetPhoneNumberResponse401 | GetPhoneNumberResponse403 | GetPhoneNumberResponse404 | GetPhoneNumberResponse429 | GetPhoneNumberResponse500 | PhoneNumber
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
    GetPhoneNumberResponse400
    | GetPhoneNumberResponse401
    | GetPhoneNumberResponse403
    | GetPhoneNumberResponse404
    | GetPhoneNumberResponse429
    | GetPhoneNumberResponse500
    | PhoneNumber
]:
    """Get a phone number

     Returns the phone number.

    Args:
        id (UUID):  Example: 2d7f9b3c-6a1e-4c8d-9f2b-5e0a7c3d1b46.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetPhoneNumberResponse400 | GetPhoneNumberResponse401 | GetPhoneNumberResponse403 | GetPhoneNumberResponse404 | GetPhoneNumberResponse429 | GetPhoneNumberResponse500 | PhoneNumber]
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
    GetPhoneNumberResponse400
    | GetPhoneNumberResponse401
    | GetPhoneNumberResponse403
    | GetPhoneNumberResponse404
    | GetPhoneNumberResponse429
    | GetPhoneNumberResponse500
    | PhoneNumber
    | None
):
    """Get a phone number

     Returns the phone number.

    Args:
        id (UUID):  Example: 2d7f9b3c-6a1e-4c8d-9f2b-5e0a7c3d1b46.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetPhoneNumberResponse400 | GetPhoneNumberResponse401 | GetPhoneNumberResponse403 | GetPhoneNumberResponse404 | GetPhoneNumberResponse429 | GetPhoneNumberResponse500 | PhoneNumber
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
