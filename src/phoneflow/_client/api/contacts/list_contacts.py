from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.list_contacts_response_200 import ListContactsResponse200
from ...models.list_contacts_response_400 import ListContactsResponse400
from ...models.list_contacts_response_401 import ListContactsResponse401
from ...models.list_contacts_response_403 import ListContactsResponse403
from ...models.list_contacts_response_429 import ListContactsResponse429
from ...models.list_contacts_response_500 import ListContactsResponse500
from ...models.list_contacts_sort_by import check_list_contacts_sort_by
from ...models.list_contacts_sort_by import ListContactsSortBy
from ...models.list_contacts_sort_dir import check_list_contacts_sort_dir
from ...models.list_contacts_sort_dir import ListContactsSortDir
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    *,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    phone_number: str | Unset = UNSET,
    external_id: str | Unset = UNSET,
    sort_by: ListContactsSortBy | Unset = "latestCallAt",
    sort_dir: ListContactsSortDir | Unset = "desc",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["page"] = page

    params["pageSize"] = page_size

    params["phoneNumber"] = phone_number

    params["externalId"] = external_id

    json_sort_by: str | Unset = UNSET
    if not isinstance(sort_by, Unset):
        json_sort_by = sort_by

    params["sortBy"] = json_sort_by

    json_sort_dir: str | Unset = UNSET
    if not isinstance(sort_dir, Unset):
        json_sort_dir = sort_dir

    params["sortDir"] = json_sort_dir

    params = {
        k: v for k, v in params.items() if v is not UNSET and v is not None
    }

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/contacts",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    ListContactsResponse200
    | ListContactsResponse400
    | ListContactsResponse401
    | ListContactsResponse403
    | ListContactsResponse429
    | ListContactsResponse500
    | None
):
    if response.status_code == 200:
        response_200 = ListContactsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ListContactsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ListContactsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ListContactsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 429:
        response_429 = ListContactsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ListContactsResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    ListContactsResponse200
    | ListContactsResponse400
    | ListContactsResponse401
    | ListContactsResponse403
    | ListContactsResponse429
    | ListContactsResponse500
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
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    phone_number: str | Unset = UNSET,
    external_id: str | Unset = UNSET,
    sort_by: ListContactsSortBy | Unset = "latestCallAt",
    sort_dir: ListContactsSortDir | Unset = "desc",
) -> Response[
    ListContactsResponse200
    | ListContactsResponse400
    | ListContactsResponse401
    | ListContactsResponse403
    | ListContactsResponse429
    | ListContactsResponse500
]:
    """List contacts

     Returns all contacts in the organization matching the filters sorted by latest call.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        phone_number (str | Unset):  Example: +14155550188.
        external_id (str | Unset):  Example: crm_48213.
        sort_by (ListContactsSortBy | Unset):  Default: 'latestCallAt'.
        sort_dir (ListContactsSortDir | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListContactsResponse200 | ListContactsResponse400 | ListContactsResponse401 | ListContactsResponse403 | ListContactsResponse429 | ListContactsResponse500]
    """

    kwargs = _get_kwargs(
        page=page,
        page_size=page_size,
        phone_number=phone_number,
        external_id=external_id,
        sort_by=sort_by,
        sort_dir=sort_dir,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    phone_number: str | Unset = UNSET,
    external_id: str | Unset = UNSET,
    sort_by: ListContactsSortBy | Unset = "latestCallAt",
    sort_dir: ListContactsSortDir | Unset = "desc",
) -> (
    ListContactsResponse200
    | ListContactsResponse400
    | ListContactsResponse401
    | ListContactsResponse403
    | ListContactsResponse429
    | ListContactsResponse500
    | None
):
    """List contacts

     Returns all contacts in the organization matching the filters sorted by latest call.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        phone_number (str | Unset):  Example: +14155550188.
        external_id (str | Unset):  Example: crm_48213.
        sort_by (ListContactsSortBy | Unset):  Default: 'latestCallAt'.
        sort_dir (ListContactsSortDir | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListContactsResponse200 | ListContactsResponse400 | ListContactsResponse401 | ListContactsResponse403 | ListContactsResponse429 | ListContactsResponse500
    """

    return sync_detailed(
        client=client,
        page=page,
        page_size=page_size,
        phone_number=phone_number,
        external_id=external_id,
        sort_by=sort_by,
        sort_dir=sort_dir,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    phone_number: str | Unset = UNSET,
    external_id: str | Unset = UNSET,
    sort_by: ListContactsSortBy | Unset = "latestCallAt",
    sort_dir: ListContactsSortDir | Unset = "desc",
) -> Response[
    ListContactsResponse200
    | ListContactsResponse400
    | ListContactsResponse401
    | ListContactsResponse403
    | ListContactsResponse429
    | ListContactsResponse500
]:
    """List contacts

     Returns all contacts in the organization matching the filters sorted by latest call.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        phone_number (str | Unset):  Example: +14155550188.
        external_id (str | Unset):  Example: crm_48213.
        sort_by (ListContactsSortBy | Unset):  Default: 'latestCallAt'.
        sort_dir (ListContactsSortDir | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListContactsResponse200 | ListContactsResponse400 | ListContactsResponse401 | ListContactsResponse403 | ListContactsResponse429 | ListContactsResponse500]
    """

    kwargs = _get_kwargs(
        page=page,
        page_size=page_size,
        phone_number=phone_number,
        external_id=external_id,
        sort_by=sort_by,
        sort_dir=sort_dir,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    phone_number: str | Unset = UNSET,
    external_id: str | Unset = UNSET,
    sort_by: ListContactsSortBy | Unset = "latestCallAt",
    sort_dir: ListContactsSortDir | Unset = "desc",
) -> (
    ListContactsResponse200
    | ListContactsResponse400
    | ListContactsResponse401
    | ListContactsResponse403
    | ListContactsResponse429
    | ListContactsResponse500
    | None
):
    """List contacts

     Returns all contacts in the organization matching the filters sorted by latest call.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        phone_number (str | Unset):  Example: +14155550188.
        external_id (str | Unset):  Example: crm_48213.
        sort_by (ListContactsSortBy | Unset):  Default: 'latestCallAt'.
        sort_dir (ListContactsSortDir | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListContactsResponse200 | ListContactsResponse400 | ListContactsResponse401 | ListContactsResponse403 | ListContactsResponse429 | ListContactsResponse500
    """

    return (
        await asyncio_detailed(
            client=client,
            page=page,
            page_size=page_size,
            phone_number=phone_number,
            external_id=external_id,
            sort_by=sort_by,
            sort_dir=sort_dir,
        )
    ).parsed
