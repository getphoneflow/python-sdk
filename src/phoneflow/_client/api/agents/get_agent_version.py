from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.agent_version import AgentVersion
from ...models.get_agent_version_response_400 import GetAgentVersionResponse400
from ...models.get_agent_version_response_401 import GetAgentVersionResponse401
from ...models.get_agent_version_response_403 import GetAgentVersionResponse403
from ...models.get_agent_version_response_404 import GetAgentVersionResponse404
from ...models.get_agent_version_response_429 import GetAgentVersionResponse429
from ...models.get_agent_version_response_500 import GetAgentVersionResponse500
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
    number: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/agents/{id}/versions/{number}".format(
            id=quote(str(id), safe=""),
            number=quote(str(number), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    AgentVersion
    | GetAgentVersionResponse400
    | GetAgentVersionResponse401
    | GetAgentVersionResponse403
    | GetAgentVersionResponse404
    | GetAgentVersionResponse429
    | GetAgentVersionResponse500
    | None
):
    if response.status_code == 200:
        response_200 = AgentVersion.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetAgentVersionResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetAgentVersionResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetAgentVersionResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetAgentVersionResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = GetAgentVersionResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetAgentVersionResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    AgentVersion
    | GetAgentVersionResponse400
    | GetAgentVersionResponse401
    | GetAgentVersionResponse403
    | GetAgentVersionResponse404
    | GetAgentVersionResponse429
    | GetAgentVersionResponse500
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    number: int,
    *,
    client: AuthenticatedClient,
) -> Response[
    AgentVersion
    | GetAgentVersionResponse400
    | GetAgentVersionResponse401
    | GetAgentVersionResponse403
    | GetAgentVersionResponse404
    | GetAgentVersionResponse429
    | GetAgentVersionResponse500
]:
    """Get an agent version

     Returns the agent version with its config.

    Args:
        id (UUID):  Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.
        number (int):  Example: 3.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentVersion | GetAgentVersionResponse400 | GetAgentVersionResponse401 | GetAgentVersionResponse403 | GetAgentVersionResponse404 | GetAgentVersionResponse429 | GetAgentVersionResponse500]
    """

    kwargs = _get_kwargs(
        id=id,
        number=number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    number: int,
    *,
    client: AuthenticatedClient,
) -> (
    AgentVersion
    | GetAgentVersionResponse400
    | GetAgentVersionResponse401
    | GetAgentVersionResponse403
    | GetAgentVersionResponse404
    | GetAgentVersionResponse429
    | GetAgentVersionResponse500
    | None
):
    """Get an agent version

     Returns the agent version with its config.

    Args:
        id (UUID):  Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.
        number (int):  Example: 3.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentVersion | GetAgentVersionResponse400 | GetAgentVersionResponse401 | GetAgentVersionResponse403 | GetAgentVersionResponse404 | GetAgentVersionResponse429 | GetAgentVersionResponse500
    """

    return sync_detailed(
        id=id,
        number=number,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    number: int,
    *,
    client: AuthenticatedClient,
) -> Response[
    AgentVersion
    | GetAgentVersionResponse400
    | GetAgentVersionResponse401
    | GetAgentVersionResponse403
    | GetAgentVersionResponse404
    | GetAgentVersionResponse429
    | GetAgentVersionResponse500
]:
    """Get an agent version

     Returns the agent version with its config.

    Args:
        id (UUID):  Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.
        number (int):  Example: 3.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentVersion | GetAgentVersionResponse400 | GetAgentVersionResponse401 | GetAgentVersionResponse403 | GetAgentVersionResponse404 | GetAgentVersionResponse429 | GetAgentVersionResponse500]
    """

    kwargs = _get_kwargs(
        id=id,
        number=number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    number: int,
    *,
    client: AuthenticatedClient,
) -> (
    AgentVersion
    | GetAgentVersionResponse400
    | GetAgentVersionResponse401
    | GetAgentVersionResponse403
    | GetAgentVersionResponse404
    | GetAgentVersionResponse429
    | GetAgentVersionResponse500
    | None
):
    """Get an agent version

     Returns the agent version with its config.

    Args:
        id (UUID):  Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.
        number (int):  Example: 3.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentVersion | GetAgentVersionResponse400 | GetAgentVersionResponse401 | GetAgentVersionResponse403 | GetAgentVersionResponse404 | GetAgentVersionResponse429 | GetAgentVersionResponse500
    """

    return (
        await asyncio_detailed(
            id=id,
            number=number,
            client=client,
        )
    ).parsed
