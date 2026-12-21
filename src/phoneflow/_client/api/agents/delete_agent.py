from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_agent_response_200 import DeleteAgentResponse200
from ...models.delete_agent_response_400 import DeleteAgentResponse400
from ...models.delete_agent_response_401 import DeleteAgentResponse401
from ...models.delete_agent_response_403 import DeleteAgentResponse403
from ...models.delete_agent_response_404 import DeleteAgentResponse404
from ...models.delete_agent_response_429 import DeleteAgentResponse429
from ...models.delete_agent_response_500 import DeleteAgentResponse500
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/agents/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    DeleteAgentResponse200
    | DeleteAgentResponse400
    | DeleteAgentResponse401
    | DeleteAgentResponse403
    | DeleteAgentResponse404
    | DeleteAgentResponse429
    | DeleteAgentResponse500
    | None
):
    if response.status_code == 200:
        response_200 = DeleteAgentResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = DeleteAgentResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = DeleteAgentResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = DeleteAgentResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = DeleteAgentResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = DeleteAgentResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = DeleteAgentResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    DeleteAgentResponse200
    | DeleteAgentResponse400
    | DeleteAgentResponse401
    | DeleteAgentResponse403
    | DeleteAgentResponse404
    | DeleteAgentResponse429
    | DeleteAgentResponse500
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
    DeleteAgentResponse200
    | DeleteAgentResponse400
    | DeleteAgentResponse401
    | DeleteAgentResponse403
    | DeleteAgentResponse404
    | DeleteAgentResponse429
    | DeleteAgentResponse500
]:
    """Delete an agent

     Deletes the agent and its versions.

    Args:
        id (UUID):  Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteAgentResponse200 | DeleteAgentResponse400 | DeleteAgentResponse401 | DeleteAgentResponse403 | DeleteAgentResponse404 | DeleteAgentResponse429 | DeleteAgentResponse500]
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
    DeleteAgentResponse200
    | DeleteAgentResponse400
    | DeleteAgentResponse401
    | DeleteAgentResponse403
    | DeleteAgentResponse404
    | DeleteAgentResponse429
    | DeleteAgentResponse500
    | None
):
    """Delete an agent

     Deletes the agent and its versions.

    Args:
        id (UUID):  Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteAgentResponse200 | DeleteAgentResponse400 | DeleteAgentResponse401 | DeleteAgentResponse403 | DeleteAgentResponse404 | DeleteAgentResponse429 | DeleteAgentResponse500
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
    DeleteAgentResponse200
    | DeleteAgentResponse400
    | DeleteAgentResponse401
    | DeleteAgentResponse403
    | DeleteAgentResponse404
    | DeleteAgentResponse429
    | DeleteAgentResponse500
]:
    """Delete an agent

     Deletes the agent and its versions.

    Args:
        id (UUID):  Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteAgentResponse200 | DeleteAgentResponse400 | DeleteAgentResponse401 | DeleteAgentResponse403 | DeleteAgentResponse404 | DeleteAgentResponse429 | DeleteAgentResponse500]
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
    DeleteAgentResponse200
    | DeleteAgentResponse400
    | DeleteAgentResponse401
    | DeleteAgentResponse403
    | DeleteAgentResponse404
    | DeleteAgentResponse429
    | DeleteAgentResponse500
    | None
):
    """Delete an agent

     Deletes the agent and its versions.

    Args:
        id (UUID):  Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteAgentResponse200 | DeleteAgentResponse400 | DeleteAgentResponse401 | DeleteAgentResponse403 | DeleteAgentResponse404 | DeleteAgentResponse429 | DeleteAgentResponse500
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
