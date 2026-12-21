from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.list_agent_versions_response_200_item import (
    ListAgentVersionsResponse200Item,
)
from ...models.list_agent_versions_response_400 import (
    ListAgentVersionsResponse400,
)
from ...models.list_agent_versions_response_401 import (
    ListAgentVersionsResponse401,
)
from ...models.list_agent_versions_response_403 import (
    ListAgentVersionsResponse403,
)
from ...models.list_agent_versions_response_404 import (
    ListAgentVersionsResponse404,
)
from ...models.list_agent_versions_response_429 import (
    ListAgentVersionsResponse429,
)
from ...models.list_agent_versions_response_500 import (
    ListAgentVersionsResponse500,
)
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/agents/{id}/versions".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    ListAgentVersionsResponse400
    | ListAgentVersionsResponse401
    | ListAgentVersionsResponse403
    | ListAgentVersionsResponse404
    | ListAgentVersionsResponse429
    | ListAgentVersionsResponse500
    | list[ListAgentVersionsResponse200Item]
    | None
):
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = ListAgentVersionsResponse200Item.from_dict(
                response_200_item_data
            )

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        response_400 = ListAgentVersionsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ListAgentVersionsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ListAgentVersionsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ListAgentVersionsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = ListAgentVersionsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ListAgentVersionsResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    ListAgentVersionsResponse400
    | ListAgentVersionsResponse401
    | ListAgentVersionsResponse403
    | ListAgentVersionsResponse404
    | ListAgentVersionsResponse429
    | ListAgentVersionsResponse500
    | list[ListAgentVersionsResponse200Item]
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
    ListAgentVersionsResponse400
    | ListAgentVersionsResponse401
    | ListAgentVersionsResponse403
    | ListAgentVersionsResponse404
    | ListAgentVersionsResponse429
    | ListAgentVersionsResponse500
    | list[ListAgentVersionsResponse200Item]
]:
    """List an agent's versions

     Returns all versions of the agent sorted by version number.

    Args:
        id (UUID):  Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListAgentVersionsResponse400 | ListAgentVersionsResponse401 | ListAgentVersionsResponse403 | ListAgentVersionsResponse404 | ListAgentVersionsResponse429 | ListAgentVersionsResponse500 | list[ListAgentVersionsResponse200Item]]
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
    ListAgentVersionsResponse400
    | ListAgentVersionsResponse401
    | ListAgentVersionsResponse403
    | ListAgentVersionsResponse404
    | ListAgentVersionsResponse429
    | ListAgentVersionsResponse500
    | list[ListAgentVersionsResponse200Item]
    | None
):
    """List an agent's versions

     Returns all versions of the agent sorted by version number.

    Args:
        id (UUID):  Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListAgentVersionsResponse400 | ListAgentVersionsResponse401 | ListAgentVersionsResponse403 | ListAgentVersionsResponse404 | ListAgentVersionsResponse429 | ListAgentVersionsResponse500 | list[ListAgentVersionsResponse200Item]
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
    ListAgentVersionsResponse400
    | ListAgentVersionsResponse401
    | ListAgentVersionsResponse403
    | ListAgentVersionsResponse404
    | ListAgentVersionsResponse429
    | ListAgentVersionsResponse500
    | list[ListAgentVersionsResponse200Item]
]:
    """List an agent's versions

     Returns all versions of the agent sorted by version number.

    Args:
        id (UUID):  Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListAgentVersionsResponse400 | ListAgentVersionsResponse401 | ListAgentVersionsResponse403 | ListAgentVersionsResponse404 | ListAgentVersionsResponse429 | ListAgentVersionsResponse500 | list[ListAgentVersionsResponse200Item]]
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
    ListAgentVersionsResponse400
    | ListAgentVersionsResponse401
    | ListAgentVersionsResponse403
    | ListAgentVersionsResponse404
    | ListAgentVersionsResponse429
    | ListAgentVersionsResponse500
    | list[ListAgentVersionsResponse200Item]
    | None
):
    """List an agent's versions

     Returns all versions of the agent sorted by version number.

    Args:
        id (UUID):  Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListAgentVersionsResponse400 | ListAgentVersionsResponse401 | ListAgentVersionsResponse403 | ListAgentVersionsResponse404 | ListAgentVersionsResponse429 | ListAgentVersionsResponse500 | list[ListAgentVersionsResponse200Item]
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
