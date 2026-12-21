from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.agent_version import AgentVersion
from ...models.publish_agent_body import PublishAgentBody
from ...models.publish_agent_response_400 import PublishAgentResponse400
from ...models.publish_agent_response_401 import PublishAgentResponse401
from ...models.publish_agent_response_403 import PublishAgentResponse403
from ...models.publish_agent_response_404 import PublishAgentResponse404
from ...models.publish_agent_response_429 import PublishAgentResponse429
from ...models.publish_agent_response_500 import PublishAgentResponse500
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
    *,
    body: PublishAgentBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/agents/{id}/publish".format(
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
    AgentVersion
    | PublishAgentResponse400
    | PublishAgentResponse401
    | PublishAgentResponse403
    | PublishAgentResponse404
    | PublishAgentResponse429
    | PublishAgentResponse500
    | None
):
    if response.status_code == 201:
        response_201 = AgentVersion.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = PublishAgentResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = PublishAgentResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = PublishAgentResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = PublishAgentResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = PublishAgentResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = PublishAgentResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    AgentVersion
    | PublishAgentResponse400
    | PublishAgentResponse401
    | PublishAgentResponse403
    | PublishAgentResponse404
    | PublishAgentResponse429
    | PublishAgentResponse500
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
    body: PublishAgentBody | Unset = UNSET,
) -> Response[
    AgentVersion
    | PublishAgentResponse400
    | PublishAgentResponse401
    | PublishAgentResponse403
    | PublishAgentResponse404
    | PublishAgentResponse429
    | PublishAgentResponse500
]:
    """Publish an agent

     Snapshots the draft config as a new version with the next version number.

    Args:
        id (UUID):  Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.
        body (PublishAgentBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentVersion | PublishAgentResponse400 | PublishAgentResponse401 | PublishAgentResponse403 | PublishAgentResponse404 | PublishAgentResponse429 | PublishAgentResponse500]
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
    body: PublishAgentBody | Unset = UNSET,
) -> (
    AgentVersion
    | PublishAgentResponse400
    | PublishAgentResponse401
    | PublishAgentResponse403
    | PublishAgentResponse404
    | PublishAgentResponse429
    | PublishAgentResponse500
    | None
):
    """Publish an agent

     Snapshots the draft config as a new version with the next version number.

    Args:
        id (UUID):  Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.
        body (PublishAgentBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentVersion | PublishAgentResponse400 | PublishAgentResponse401 | PublishAgentResponse403 | PublishAgentResponse404 | PublishAgentResponse429 | PublishAgentResponse500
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
    body: PublishAgentBody | Unset = UNSET,
) -> Response[
    AgentVersion
    | PublishAgentResponse400
    | PublishAgentResponse401
    | PublishAgentResponse403
    | PublishAgentResponse404
    | PublishAgentResponse429
    | PublishAgentResponse500
]:
    """Publish an agent

     Snapshots the draft config as a new version with the next version number.

    Args:
        id (UUID):  Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.
        body (PublishAgentBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentVersion | PublishAgentResponse400 | PublishAgentResponse401 | PublishAgentResponse403 | PublishAgentResponse404 | PublishAgentResponse429 | PublishAgentResponse500]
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
    body: PublishAgentBody | Unset = UNSET,
) -> (
    AgentVersion
    | PublishAgentResponse400
    | PublishAgentResponse401
    | PublishAgentResponse403
    | PublishAgentResponse404
    | PublishAgentResponse429
    | PublishAgentResponse500
    | None
):
    """Publish an agent

     Snapshots the draft config as a new version with the next version number.

    Args:
        id (UUID):  Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.
        body (PublishAgentBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentVersion | PublishAgentResponse400 | PublishAgentResponse401 | PublishAgentResponse403 | PublishAgentResponse404 | PublishAgentResponse429 | PublishAgentResponse500
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
