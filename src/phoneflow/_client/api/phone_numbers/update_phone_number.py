from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.phone_number import PhoneNumber
from ...models.update_phone_number_body import UpdatePhoneNumberBody
from ...models.update_phone_number_response_400 import (
    UpdatePhoneNumberResponse400,
)
from ...models.update_phone_number_response_401 import (
    UpdatePhoneNumberResponse401,
)
from ...models.update_phone_number_response_403 import (
    UpdatePhoneNumberResponse403,
)
from ...models.update_phone_number_response_404 import (
    UpdatePhoneNumberResponse404,
)
from ...models.update_phone_number_response_409 import (
    UpdatePhoneNumberResponse409,
)
from ...models.update_phone_number_response_429 import (
    UpdatePhoneNumberResponse429,
)
from ...models.update_phone_number_response_500 import (
    UpdatePhoneNumberResponse500,
)
from ...models.update_phone_number_response_502 import (
    UpdatePhoneNumberResponse502,
)
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
    *,
    body: UpdatePhoneNumberBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/phone-numbers/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    PhoneNumber
    | UpdatePhoneNumberResponse400
    | UpdatePhoneNumberResponse401
    | UpdatePhoneNumberResponse403
    | UpdatePhoneNumberResponse404
    | UpdatePhoneNumberResponse409
    | UpdatePhoneNumberResponse429
    | UpdatePhoneNumberResponse500
    | UpdatePhoneNumberResponse502
    | None
):
    if response.status_code == 200:
        response_200 = PhoneNumber.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = UpdatePhoneNumberResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = UpdatePhoneNumberResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = UpdatePhoneNumberResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = UpdatePhoneNumberResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = UpdatePhoneNumberResponse409.from_dict(response.json())

        return response_409

    if response.status_code == 429:
        response_429 = UpdatePhoneNumberResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = UpdatePhoneNumberResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = UpdatePhoneNumberResponse502.from_dict(response.json())

        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    PhoneNumber
    | UpdatePhoneNumberResponse400
    | UpdatePhoneNumberResponse401
    | UpdatePhoneNumberResponse403
    | UpdatePhoneNumberResponse404
    | UpdatePhoneNumberResponse409
    | UpdatePhoneNumberResponse429
    | UpdatePhoneNumberResponse500
    | UpdatePhoneNumberResponse502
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
    body: UpdatePhoneNumberBody | Unset = UNSET,
) -> Response[
    PhoneNumber
    | UpdatePhoneNumberResponse400
    | UpdatePhoneNumberResponse401
    | UpdatePhoneNumberResponse403
    | UpdatePhoneNumberResponse404
    | UpdatePhoneNumberResponse409
    | UpdatePhoneNumberResponse429
    | UpdatePhoneNumberResponse500
    | UpdatePhoneNumberResponse502
]:
    """Update a phone number

     Updates the phone number. Set `agentId` to the agent that answers its inbound calls, or to null to
    stop answering.

    Args:
        id (UUID):  Example: 2d7f9b3c-6a1e-4c8d-9f2b-5e0a7c3d1b46.
        body (UpdatePhoneNumberBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PhoneNumber | UpdatePhoneNumberResponse400 | UpdatePhoneNumberResponse401 | UpdatePhoneNumberResponse403 | UpdatePhoneNumberResponse404 | UpdatePhoneNumberResponse409 | UpdatePhoneNumberResponse429 | UpdatePhoneNumberResponse500 | UpdatePhoneNumberResponse502]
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
    body: UpdatePhoneNumberBody | Unset = UNSET,
) -> (
    PhoneNumber
    | UpdatePhoneNumberResponse400
    | UpdatePhoneNumberResponse401
    | UpdatePhoneNumberResponse403
    | UpdatePhoneNumberResponse404
    | UpdatePhoneNumberResponse409
    | UpdatePhoneNumberResponse429
    | UpdatePhoneNumberResponse500
    | UpdatePhoneNumberResponse502
    | None
):
    """Update a phone number

     Updates the phone number. Set `agentId` to the agent that answers its inbound calls, or to null to
    stop answering.

    Args:
        id (UUID):  Example: 2d7f9b3c-6a1e-4c8d-9f2b-5e0a7c3d1b46.
        body (UpdatePhoneNumberBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PhoneNumber | UpdatePhoneNumberResponse400 | UpdatePhoneNumberResponse401 | UpdatePhoneNumberResponse403 | UpdatePhoneNumberResponse404 | UpdatePhoneNumberResponse409 | UpdatePhoneNumberResponse429 | UpdatePhoneNumberResponse500 | UpdatePhoneNumberResponse502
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
    body: UpdatePhoneNumberBody | Unset = UNSET,
) -> Response[
    PhoneNumber
    | UpdatePhoneNumberResponse400
    | UpdatePhoneNumberResponse401
    | UpdatePhoneNumberResponse403
    | UpdatePhoneNumberResponse404
    | UpdatePhoneNumberResponse409
    | UpdatePhoneNumberResponse429
    | UpdatePhoneNumberResponse500
    | UpdatePhoneNumberResponse502
]:
    """Update a phone number

     Updates the phone number. Set `agentId` to the agent that answers its inbound calls, or to null to
    stop answering.

    Args:
        id (UUID):  Example: 2d7f9b3c-6a1e-4c8d-9f2b-5e0a7c3d1b46.
        body (UpdatePhoneNumberBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PhoneNumber | UpdatePhoneNumberResponse400 | UpdatePhoneNumberResponse401 | UpdatePhoneNumberResponse403 | UpdatePhoneNumberResponse404 | UpdatePhoneNumberResponse409 | UpdatePhoneNumberResponse429 | UpdatePhoneNumberResponse500 | UpdatePhoneNumberResponse502]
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
    body: UpdatePhoneNumberBody | Unset = UNSET,
) -> (
    PhoneNumber
    | UpdatePhoneNumberResponse400
    | UpdatePhoneNumberResponse401
    | UpdatePhoneNumberResponse403
    | UpdatePhoneNumberResponse404
    | UpdatePhoneNumberResponse409
    | UpdatePhoneNumberResponse429
    | UpdatePhoneNumberResponse500
    | UpdatePhoneNumberResponse502
    | None
):
    """Update a phone number

     Updates the phone number. Set `agentId` to the agent that answers its inbound calls, or to null to
    stop answering.

    Args:
        id (UUID):  Example: 2d7f9b3c-6a1e-4c8d-9f2b-5e0a7c3d1b46.
        body (UpdatePhoneNumberBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PhoneNumber | UpdatePhoneNumberResponse400 | UpdatePhoneNumberResponse401 | UpdatePhoneNumberResponse403 | UpdatePhoneNumberResponse404 | UpdatePhoneNumberResponse409 | UpdatePhoneNumberResponse429 | UpdatePhoneNumberResponse500 | UpdatePhoneNumberResponse502
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
