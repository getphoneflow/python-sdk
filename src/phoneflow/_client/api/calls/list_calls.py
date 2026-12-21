from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.list_calls_channel import check_list_calls_channel
from ...models.list_calls_channel import ListCallsChannel
from ...models.list_calls_direction import check_list_calls_direction
from ...models.list_calls_direction import ListCallsDirection
from ...models.list_calls_response_200 import ListCallsResponse200
from ...models.list_calls_response_400 import ListCallsResponse400
from ...models.list_calls_response_401 import ListCallsResponse401
from ...models.list_calls_response_403 import ListCallsResponse403
from ...models.list_calls_response_429 import ListCallsResponse429
from ...models.list_calls_response_500 import ListCallsResponse500
from ...models.list_calls_sort_by import check_list_calls_sort_by
from ...models.list_calls_sort_by import ListCallsSortBy
from ...models.list_calls_sort_dir import check_list_calls_sort_dir
from ...models.list_calls_sort_dir import ListCallsSortDir
from ...models.list_calls_status import check_list_calls_status
from ...models.list_calls_status import ListCallsStatus
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


def _get_kwargs(
    *,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    agent_id: UUID | Unset = UNSET,
    batch_call_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    channel: ListCallsChannel | Unset = UNSET,
    direction: ListCallsDirection | Unset = UNSET,
    status: ListCallsStatus | Unset = UNSET,
    started_after: datetime.datetime | Unset = UNSET,
    started_before: datetime.datetime | Unset = UNSET,
    sort_by: ListCallsSortBy | Unset = "startedAt",
    sort_dir: ListCallsSortDir | Unset = "desc",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["page"] = page

    params["pageSize"] = page_size

    json_agent_id: str | Unset = UNSET
    if not isinstance(agent_id, Unset):
        json_agent_id = str(agent_id)
    params["agentId"] = json_agent_id

    json_batch_call_id: str | Unset = UNSET
    if not isinstance(batch_call_id, Unset):
        json_batch_call_id = str(batch_call_id)
    params["batchCallId"] = json_batch_call_id

    json_contact_id: str | Unset = UNSET
    if not isinstance(contact_id, Unset):
        json_contact_id = str(contact_id)
    params["contactId"] = json_contact_id

    json_channel: str | Unset = UNSET
    if not isinstance(channel, Unset):
        json_channel = channel

    params["channel"] = json_channel

    json_direction: str | Unset = UNSET
    if not isinstance(direction, Unset):
        json_direction = direction

    params["direction"] = json_direction

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_started_after: str | Unset = UNSET
    if not isinstance(started_after, Unset):
        json_started_after = started_after.isoformat()
    params["startedAfter"] = json_started_after

    json_started_before: str | Unset = UNSET
    if not isinstance(started_before, Unset):
        json_started_before = started_before.isoformat()
    params["startedBefore"] = json_started_before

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
        "url": "/v1/calls",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    ListCallsResponse200
    | ListCallsResponse400
    | ListCallsResponse401
    | ListCallsResponse403
    | ListCallsResponse429
    | ListCallsResponse500
    | None
):
    if response.status_code == 200:
        response_200 = ListCallsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ListCallsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ListCallsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ListCallsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 429:
        response_429 = ListCallsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ListCallsResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    ListCallsResponse200
    | ListCallsResponse400
    | ListCallsResponse401
    | ListCallsResponse403
    | ListCallsResponse429
    | ListCallsResponse500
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
    agent_id: UUID | Unset = UNSET,
    batch_call_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    channel: ListCallsChannel | Unset = UNSET,
    direction: ListCallsDirection | Unset = UNSET,
    status: ListCallsStatus | Unset = UNSET,
    started_after: datetime.datetime | Unset = UNSET,
    started_before: datetime.datetime | Unset = UNSET,
    sort_by: ListCallsSortBy | Unset = "startedAt",
    sort_dir: ListCallsSortDir | Unset = "desc",
) -> Response[
    ListCallsResponse200
    | ListCallsResponse400
    | ListCallsResponse401
    | ListCallsResponse403
    | ListCallsResponse429
    | ListCallsResponse500
]:
    """List calls

     Returns all calls in the organization matching the filters sorted by start time, without transcripts
    and extraction results.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        agent_id (UUID | Unset):
        batch_call_id (UUID | Unset):
        contact_id (UUID | Unset):
        channel (ListCallsChannel | Unset):  Example: phone_call.
        direction (ListCallsDirection | Unset):  Example: outbound.
        status (ListCallsStatus | Unset):  Example: completed.
        started_after (datetime.datetime | Unset):  Example: 2026-11-01T00:00:00.000Z.
        started_before (datetime.datetime | Unset):  Example: 2026-12-01T00:00:00.000Z.
        sort_by (ListCallsSortBy | Unset):  Default: 'startedAt'.
        sort_dir (ListCallsSortDir | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListCallsResponse200 | ListCallsResponse400 | ListCallsResponse401 | ListCallsResponse403 | ListCallsResponse429 | ListCallsResponse500]
    """

    kwargs = _get_kwargs(
        page=page,
        page_size=page_size,
        agent_id=agent_id,
        batch_call_id=batch_call_id,
        contact_id=contact_id,
        channel=channel,
        direction=direction,
        status=status,
        started_after=started_after,
        started_before=started_before,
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
    agent_id: UUID | Unset = UNSET,
    batch_call_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    channel: ListCallsChannel | Unset = UNSET,
    direction: ListCallsDirection | Unset = UNSET,
    status: ListCallsStatus | Unset = UNSET,
    started_after: datetime.datetime | Unset = UNSET,
    started_before: datetime.datetime | Unset = UNSET,
    sort_by: ListCallsSortBy | Unset = "startedAt",
    sort_dir: ListCallsSortDir | Unset = "desc",
) -> (
    ListCallsResponse200
    | ListCallsResponse400
    | ListCallsResponse401
    | ListCallsResponse403
    | ListCallsResponse429
    | ListCallsResponse500
    | None
):
    """List calls

     Returns all calls in the organization matching the filters sorted by start time, without transcripts
    and extraction results.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        agent_id (UUID | Unset):
        batch_call_id (UUID | Unset):
        contact_id (UUID | Unset):
        channel (ListCallsChannel | Unset):  Example: phone_call.
        direction (ListCallsDirection | Unset):  Example: outbound.
        status (ListCallsStatus | Unset):  Example: completed.
        started_after (datetime.datetime | Unset):  Example: 2026-11-01T00:00:00.000Z.
        started_before (datetime.datetime | Unset):  Example: 2026-12-01T00:00:00.000Z.
        sort_by (ListCallsSortBy | Unset):  Default: 'startedAt'.
        sort_dir (ListCallsSortDir | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListCallsResponse200 | ListCallsResponse400 | ListCallsResponse401 | ListCallsResponse403 | ListCallsResponse429 | ListCallsResponse500
    """

    return sync_detailed(
        client=client,
        page=page,
        page_size=page_size,
        agent_id=agent_id,
        batch_call_id=batch_call_id,
        contact_id=contact_id,
        channel=channel,
        direction=direction,
        status=status,
        started_after=started_after,
        started_before=started_before,
        sort_by=sort_by,
        sort_dir=sort_dir,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    agent_id: UUID | Unset = UNSET,
    batch_call_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    channel: ListCallsChannel | Unset = UNSET,
    direction: ListCallsDirection | Unset = UNSET,
    status: ListCallsStatus | Unset = UNSET,
    started_after: datetime.datetime | Unset = UNSET,
    started_before: datetime.datetime | Unset = UNSET,
    sort_by: ListCallsSortBy | Unset = "startedAt",
    sort_dir: ListCallsSortDir | Unset = "desc",
) -> Response[
    ListCallsResponse200
    | ListCallsResponse400
    | ListCallsResponse401
    | ListCallsResponse403
    | ListCallsResponse429
    | ListCallsResponse500
]:
    """List calls

     Returns all calls in the organization matching the filters sorted by start time, without transcripts
    and extraction results.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        agent_id (UUID | Unset):
        batch_call_id (UUID | Unset):
        contact_id (UUID | Unset):
        channel (ListCallsChannel | Unset):  Example: phone_call.
        direction (ListCallsDirection | Unset):  Example: outbound.
        status (ListCallsStatus | Unset):  Example: completed.
        started_after (datetime.datetime | Unset):  Example: 2026-11-01T00:00:00.000Z.
        started_before (datetime.datetime | Unset):  Example: 2026-12-01T00:00:00.000Z.
        sort_by (ListCallsSortBy | Unset):  Default: 'startedAt'.
        sort_dir (ListCallsSortDir | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListCallsResponse200 | ListCallsResponse400 | ListCallsResponse401 | ListCallsResponse403 | ListCallsResponse429 | ListCallsResponse500]
    """

    kwargs = _get_kwargs(
        page=page,
        page_size=page_size,
        agent_id=agent_id,
        batch_call_id=batch_call_id,
        contact_id=contact_id,
        channel=channel,
        direction=direction,
        status=status,
        started_after=started_after,
        started_before=started_before,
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
    agent_id: UUID | Unset = UNSET,
    batch_call_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    channel: ListCallsChannel | Unset = UNSET,
    direction: ListCallsDirection | Unset = UNSET,
    status: ListCallsStatus | Unset = UNSET,
    started_after: datetime.datetime | Unset = UNSET,
    started_before: datetime.datetime | Unset = UNSET,
    sort_by: ListCallsSortBy | Unset = "startedAt",
    sort_dir: ListCallsSortDir | Unset = "desc",
) -> (
    ListCallsResponse200
    | ListCallsResponse400
    | ListCallsResponse401
    | ListCallsResponse403
    | ListCallsResponse429
    | ListCallsResponse500
    | None
):
    """List calls

     Returns all calls in the organization matching the filters sorted by start time, without transcripts
    and extraction results.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        agent_id (UUID | Unset):
        batch_call_id (UUID | Unset):
        contact_id (UUID | Unset):
        channel (ListCallsChannel | Unset):  Example: phone_call.
        direction (ListCallsDirection | Unset):  Example: outbound.
        status (ListCallsStatus | Unset):  Example: completed.
        started_after (datetime.datetime | Unset):  Example: 2026-11-01T00:00:00.000Z.
        started_before (datetime.datetime | Unset):  Example: 2026-12-01T00:00:00.000Z.
        sort_by (ListCallsSortBy | Unset):  Default: 'startedAt'.
        sort_dir (ListCallsSortDir | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListCallsResponse200 | ListCallsResponse400 | ListCallsResponse401 | ListCallsResponse403 | ListCallsResponse429 | ListCallsResponse500
    """

    return (
        await asyncio_detailed(
            client=client,
            page=page,
            page_size=page_size,
            agent_id=agent_id,
            batch_call_id=batch_call_id,
            contact_id=contact_id,
            channel=channel,
            direction=direction,
            status=status,
            started_after=started_after,
            started_before=started_before,
            sort_by=sort_by,
            sort_dir=sort_dir,
        )
    ).parsed
