from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_phone_number_response_200 import (
    DeletePhoneNumberResponse200,
)
from ...models.delete_phone_number_response_400 import (
    DeletePhoneNumberResponse400,
)
from ...models.delete_phone_number_response_401 import (
    DeletePhoneNumberResponse401,
)
from ...models.delete_phone_number_response_403 import (
    DeletePhoneNumberResponse403,
)
from ...models.delete_phone_number_response_404 import (
    DeletePhoneNumberResponse404,
)
from ...models.delete_phone_number_response_429 import (
    DeletePhoneNumberResponse429,
)
from ...models.delete_phone_number_response_500 import (
    DeletePhoneNumberResponse500,
)
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/phone-numbers/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    DeletePhoneNumberResponse200
    | DeletePhoneNumberResponse400
    | DeletePhoneNumberResponse401
    | DeletePhoneNumberResponse403
    | DeletePhoneNumberResponse404
    | DeletePhoneNumberResponse429
    | DeletePhoneNumberResponse500
    | None
):
    if response.status_code == 200:
        response_200 = DeletePhoneNumberResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = DeletePhoneNumberResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = DeletePhoneNumberResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = DeletePhoneNumberResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = DeletePhoneNumberResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = DeletePhoneNumberResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = DeletePhoneNumberResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    DeletePhoneNumberResponse200
    | DeletePhoneNumberResponse400
    | DeletePhoneNumberResponse401
    | DeletePhoneNumberResponse403
    | DeletePhoneNumberResponse404
    | DeletePhoneNumberResponse429
    | DeletePhoneNumberResponse500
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
    DeletePhoneNumberResponse200
    | DeletePhoneNumberResponse400
    | DeletePhoneNumberResponse401
    | DeletePhoneNumberResponse403
    | DeletePhoneNumberResponse404
    | DeletePhoneNumberResponse429
    | DeletePhoneNumberResponse500
]:
    """Delete a phone number

     Deletes the phone number and its SIP trunk.

    Args:
        id (UUID):  Example: 2d7f9b3c-6a1e-4c8d-9f2b-5e0a7c3d1b46.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeletePhoneNumberResponse200 | DeletePhoneNumberResponse400 | DeletePhoneNumberResponse401 | DeletePhoneNumberResponse403 | DeletePhoneNumberResponse404 | DeletePhoneNumberResponse429 | DeletePhoneNumberResponse500]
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
    DeletePhoneNumberResponse200
    | DeletePhoneNumberResponse400
    | DeletePhoneNumberResponse401
    | DeletePhoneNumberResponse403
    | DeletePhoneNumberResponse404
    | DeletePhoneNumberResponse429
    | DeletePhoneNumberResponse500
    | None
):
    """Delete a phone number

     Deletes the phone number and its SIP trunk.

    Args:
        id (UUID):  Example: 2d7f9b3c-6a1e-4c8d-9f2b-5e0a7c3d1b46.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeletePhoneNumberResponse200 | DeletePhoneNumberResponse400 | DeletePhoneNumberResponse401 | DeletePhoneNumberResponse403 | DeletePhoneNumberResponse404 | DeletePhoneNumberResponse429 | DeletePhoneNumberResponse500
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
    DeletePhoneNumberResponse200
    | DeletePhoneNumberResponse400
    | DeletePhoneNumberResponse401
    | DeletePhoneNumberResponse403
    | DeletePhoneNumberResponse404
    | DeletePhoneNumberResponse429
    | DeletePhoneNumberResponse500
]:
    """Delete a phone number

     Deletes the phone number and its SIP trunk.

    Args:
        id (UUID):  Example: 2d7f9b3c-6a1e-4c8d-9f2b-5e0a7c3d1b46.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeletePhoneNumberResponse200 | DeletePhoneNumberResponse400 | DeletePhoneNumberResponse401 | DeletePhoneNumberResponse403 | DeletePhoneNumberResponse404 | DeletePhoneNumberResponse429 | DeletePhoneNumberResponse500]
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
    DeletePhoneNumberResponse200
    | DeletePhoneNumberResponse400
    | DeletePhoneNumberResponse401
    | DeletePhoneNumberResponse403
    | DeletePhoneNumberResponse404
    | DeletePhoneNumberResponse429
    | DeletePhoneNumberResponse500
    | None
):
    """Delete a phone number

     Deletes the phone number and its SIP trunk.

    Args:
        id (UUID):  Example: 2d7f9b3c-6a1e-4c8d-9f2b-5e0a7c3d1b46.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeletePhoneNumberResponse200 | DeletePhoneNumberResponse400 | DeletePhoneNumberResponse401 | DeletePhoneNumberResponse403 | DeletePhoneNumberResponse404 | DeletePhoneNumberResponse429 | DeletePhoneNumberResponse500
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
