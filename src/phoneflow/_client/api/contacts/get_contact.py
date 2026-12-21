from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.contact import Contact
from ...models.get_contact_response_400 import GetContactResponse400
from ...models.get_contact_response_401 import GetContactResponse401
from ...models.get_contact_response_403 import GetContactResponse403
from ...models.get_contact_response_404 import GetContactResponse404
from ...models.get_contact_response_429 import GetContactResponse429
from ...models.get_contact_response_500 import GetContactResponse500
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/contacts/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    Contact
    | GetContactResponse400
    | GetContactResponse401
    | GetContactResponse403
    | GetContactResponse404
    | GetContactResponse429
    | GetContactResponse500
    | None
):
    if response.status_code == 200:
        response_200 = Contact.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetContactResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetContactResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetContactResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetContactResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = GetContactResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetContactResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    Contact
    | GetContactResponse400
    | GetContactResponse401
    | GetContactResponse403
    | GetContactResponse404
    | GetContactResponse429
    | GetContactResponse500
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
    Contact
    | GetContactResponse400
    | GetContactResponse401
    | GetContactResponse403
    | GetContactResponse404
    | GetContactResponse429
    | GetContactResponse500
]:
    """Get a contact

     Returns the contact.

    Args:
        id (UUID):  Example: 4e8b2c6a-1f3d-4a9e-b7c5-8d0f6e2a4b19.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Contact | GetContactResponse400 | GetContactResponse401 | GetContactResponse403 | GetContactResponse404 | GetContactResponse429 | GetContactResponse500]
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
    Contact
    | GetContactResponse400
    | GetContactResponse401
    | GetContactResponse403
    | GetContactResponse404
    | GetContactResponse429
    | GetContactResponse500
    | None
):
    """Get a contact

     Returns the contact.

    Args:
        id (UUID):  Example: 4e8b2c6a-1f3d-4a9e-b7c5-8d0f6e2a4b19.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Contact | GetContactResponse400 | GetContactResponse401 | GetContactResponse403 | GetContactResponse404 | GetContactResponse429 | GetContactResponse500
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
    Contact
    | GetContactResponse400
    | GetContactResponse401
    | GetContactResponse403
    | GetContactResponse404
    | GetContactResponse429
    | GetContactResponse500
]:
    """Get a contact

     Returns the contact.

    Args:
        id (UUID):  Example: 4e8b2c6a-1f3d-4a9e-b7c5-8d0f6e2a4b19.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Contact | GetContactResponse400 | GetContactResponse401 | GetContactResponse403 | GetContactResponse404 | GetContactResponse429 | GetContactResponse500]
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
    Contact
    | GetContactResponse400
    | GetContactResponse401
    | GetContactResponse403
    | GetContactResponse404
    | GetContactResponse429
    | GetContactResponse500
    | None
):
    """Get a contact

     Returns the contact.

    Args:
        id (UUID):  Example: 4e8b2c6a-1f3d-4a9e-b7c5-8d0f6e2a4b19.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Contact | GetContactResponse400 | GetContactResponse401 | GetContactResponse403 | GetContactResponse404 | GetContactResponse429 | GetContactResponse500
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
