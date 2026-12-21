from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.agent import Agent
from ...models.create_agent_body import CreateAgentBody
from ...models.create_agent_response_400 import CreateAgentResponse400
from ...models.create_agent_response_401 import CreateAgentResponse401
from ...models.create_agent_response_403 import CreateAgentResponse403
from ...models.create_agent_response_429 import CreateAgentResponse429
from ...models.create_agent_response_500 import CreateAgentResponse500
from typing import cast


def _get_kwargs(
    *,
    body: CreateAgentBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/agents",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    Agent
    | CreateAgentResponse400
    | CreateAgentResponse401
    | CreateAgentResponse403
    | CreateAgentResponse429
    | CreateAgentResponse500
    | None
):
    if response.status_code == 201:
        response_201 = Agent.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = CreateAgentResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = CreateAgentResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = CreateAgentResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 429:
        response_429 = CreateAgentResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = CreateAgentResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    Agent
    | CreateAgentResponse400
    | CreateAgentResponse401
    | CreateAgentResponse403
    | CreateAgentResponse429
    | CreateAgentResponse500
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
    body: CreateAgentBody,
) -> Response[
    Agent
    | CreateAgentResponse400
    | CreateAgentResponse401
    | CreateAgentResponse403
    | CreateAgentResponse429
    | CreateAgentResponse500
]:
    """Create an agent

     Creates an agent with a draft config.

    Args:
        body (CreateAgentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Agent | CreateAgentResponse400 | CreateAgentResponse401 | CreateAgentResponse403 | CreateAgentResponse429 | CreateAgentResponse500]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CreateAgentBody,
) -> (
    Agent
    | CreateAgentResponse400
    | CreateAgentResponse401
    | CreateAgentResponse403
    | CreateAgentResponse429
    | CreateAgentResponse500
    | None
):
    """Create an agent

     Creates an agent with a draft config.

    Args:
        body (CreateAgentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Agent | CreateAgentResponse400 | CreateAgentResponse401 | CreateAgentResponse403 | CreateAgentResponse429 | CreateAgentResponse500
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateAgentBody,
) -> Response[
    Agent
    | CreateAgentResponse400
    | CreateAgentResponse401
    | CreateAgentResponse403
    | CreateAgentResponse429
    | CreateAgentResponse500
]:
    """Create an agent

     Creates an agent with a draft config.

    Args:
        body (CreateAgentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Agent | CreateAgentResponse400 | CreateAgentResponse401 | CreateAgentResponse403 | CreateAgentResponse429 | CreateAgentResponse500]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateAgentBody,
) -> (
    Agent
    | CreateAgentResponse400
    | CreateAgentResponse401
    | CreateAgentResponse403
    | CreateAgentResponse429
    | CreateAgentResponse500
    | None
):
    """Create an agent

     Creates an agent with a draft config.

    Args:
        body (CreateAgentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Agent | CreateAgentResponse400 | CreateAgentResponse401 | CreateAgentResponse403 | CreateAgentResponse429 | CreateAgentResponse500
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
