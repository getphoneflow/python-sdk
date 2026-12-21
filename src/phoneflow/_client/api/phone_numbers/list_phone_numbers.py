from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.list_phone_numbers_response_401 import (
    ListPhoneNumbersResponse401,
)
from ...models.list_phone_numbers_response_403 import (
    ListPhoneNumbersResponse403,
)
from ...models.list_phone_numbers_response_429 import (
    ListPhoneNumbersResponse429,
)
from ...models.list_phone_numbers_response_500 import (
    ListPhoneNumbersResponse500,
)
from ...models.phone_number import PhoneNumber
from typing import cast


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/phone-numbers",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    ListPhoneNumbersResponse401
    | ListPhoneNumbersResponse403
    | ListPhoneNumbersResponse429
    | ListPhoneNumbersResponse500
    | list[PhoneNumber]
    | None
):
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = PhoneNumber.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 401:
        response_401 = ListPhoneNumbersResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ListPhoneNumbersResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 429:
        response_429 = ListPhoneNumbersResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ListPhoneNumbersResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    ListPhoneNumbersResponse401
    | ListPhoneNumbersResponse403
    | ListPhoneNumbersResponse429
    | ListPhoneNumbersResponse500
    | list[PhoneNumber]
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
) -> Response[
    ListPhoneNumbersResponse401
    | ListPhoneNumbersResponse403
    | ListPhoneNumbersResponse429
    | ListPhoneNumbersResponse500
    | list[PhoneNumber]
]:
    """List phone numbers

     Returns all phone numbers in the organization sorted by creation date.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListPhoneNumbersResponse401 | ListPhoneNumbersResponse403 | ListPhoneNumbersResponse429 | ListPhoneNumbersResponse500 | list[PhoneNumber]]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> (
    ListPhoneNumbersResponse401
    | ListPhoneNumbersResponse403
    | ListPhoneNumbersResponse429
    | ListPhoneNumbersResponse500
    | list[PhoneNumber]
    | None
):
    """List phone numbers

     Returns all phone numbers in the organization sorted by creation date.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListPhoneNumbersResponse401 | ListPhoneNumbersResponse403 | ListPhoneNumbersResponse429 | ListPhoneNumbersResponse500 | list[PhoneNumber]
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[
    ListPhoneNumbersResponse401
    | ListPhoneNumbersResponse403
    | ListPhoneNumbersResponse429
    | ListPhoneNumbersResponse500
    | list[PhoneNumber]
]:
    """List phone numbers

     Returns all phone numbers in the organization sorted by creation date.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListPhoneNumbersResponse401 | ListPhoneNumbersResponse403 | ListPhoneNumbersResponse429 | ListPhoneNumbersResponse500 | list[PhoneNumber]]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> (
    ListPhoneNumbersResponse401
    | ListPhoneNumbersResponse403
    | ListPhoneNumbersResponse429
    | ListPhoneNumbersResponse500
    | list[PhoneNumber]
    | None
):
    """List phone numbers

     Returns all phone numbers in the organization sorted by creation date.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListPhoneNumbersResponse401 | ListPhoneNumbersResponse403 | ListPhoneNumbersResponse429 | ListPhoneNumbersResponse500 | list[PhoneNumber]
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
