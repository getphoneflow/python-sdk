from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.list_agents_response_200_item import ListAgentsResponse200Item
from ...models.list_agents_response_401 import ListAgentsResponse401
from ...models.list_agents_response_403 import ListAgentsResponse403
from ...models.list_agents_response_429 import ListAgentsResponse429
from ...models.list_agents_response_500 import ListAgentsResponse500
from typing import cast


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/agents",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    ListAgentsResponse401
    | ListAgentsResponse403
    | ListAgentsResponse429
    | ListAgentsResponse500
    | list[ListAgentsResponse200Item]
    | None
):
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = ListAgentsResponse200Item.from_dict(
                response_200_item_data
            )

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 401:
        response_401 = ListAgentsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ListAgentsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 429:
        response_429 = ListAgentsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ListAgentsResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    ListAgentsResponse401
    | ListAgentsResponse403
    | ListAgentsResponse429
    | ListAgentsResponse500
    | list[ListAgentsResponse200Item]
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
    ListAgentsResponse401
    | ListAgentsResponse403
    | ListAgentsResponse429
    | ListAgentsResponse500
    | list[ListAgentsResponse200Item]
]:
    """List agents

     Returns all agents in the organization sorted by last updated.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListAgentsResponse401 | ListAgentsResponse403 | ListAgentsResponse429 | ListAgentsResponse500 | list[ListAgentsResponse200Item]]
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
    ListAgentsResponse401
    | ListAgentsResponse403
    | ListAgentsResponse429
    | ListAgentsResponse500
    | list[ListAgentsResponse200Item]
    | None
):
    """List agents

     Returns all agents in the organization sorted by last updated.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListAgentsResponse401 | ListAgentsResponse403 | ListAgentsResponse429 | ListAgentsResponse500 | list[ListAgentsResponse200Item]
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[
    ListAgentsResponse401
    | ListAgentsResponse403
    | ListAgentsResponse429
    | ListAgentsResponse500
    | list[ListAgentsResponse200Item]
]:
    """List agents

     Returns all agents in the organization sorted by last updated.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListAgentsResponse401 | ListAgentsResponse403 | ListAgentsResponse429 | ListAgentsResponse500 | list[ListAgentsResponse200Item]]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> (
    ListAgentsResponse401
    | ListAgentsResponse403
    | ListAgentsResponse429
    | ListAgentsResponse500
    | list[ListAgentsResponse200Item]
    | None
):
    """List agents

     Returns all agents in the organization sorted by last updated.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListAgentsResponse401 | ListAgentsResponse403 | ListAgentsResponse429 | ListAgentsResponse500 | list[ListAgentsResponse200Item]
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
