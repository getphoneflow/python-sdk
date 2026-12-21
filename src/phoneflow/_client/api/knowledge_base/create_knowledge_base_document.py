from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_knowledge_base_document_body import (
    CreateKnowledgeBaseDocumentBody,
)
from ...models.create_knowledge_base_document_response_400 import (
    CreateKnowledgeBaseDocumentResponse400,
)
from ...models.create_knowledge_base_document_response_401 import (
    CreateKnowledgeBaseDocumentResponse401,
)
from ...models.create_knowledge_base_document_response_403 import (
    CreateKnowledgeBaseDocumentResponse403,
)
from ...models.create_knowledge_base_document_response_429 import (
    CreateKnowledgeBaseDocumentResponse429,
)
from ...models.create_knowledge_base_document_response_500 import (
    CreateKnowledgeBaseDocumentResponse500,
)
from ...models.create_knowledge_base_document_response_503 import (
    CreateKnowledgeBaseDocumentResponse503,
)
from ...models.knowledge_base_document import KnowledgeBaseDocument
from typing import cast


def _get_kwargs(
    *,
    body: CreateKnowledgeBaseDocumentBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/knowledge-base/documents",
    }

    _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    CreateKnowledgeBaseDocumentResponse400
    | CreateKnowledgeBaseDocumentResponse401
    | CreateKnowledgeBaseDocumentResponse403
    | CreateKnowledgeBaseDocumentResponse429
    | CreateKnowledgeBaseDocumentResponse500
    | CreateKnowledgeBaseDocumentResponse503
    | KnowledgeBaseDocument
    | None
):
    if response.status_code == 201:
        response_201 = KnowledgeBaseDocument.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = CreateKnowledgeBaseDocumentResponse400.from_dict(
            response.json()
        )

        return response_400

    if response.status_code == 401:
        response_401 = CreateKnowledgeBaseDocumentResponse401.from_dict(
            response.json()
        )

        return response_401

    if response.status_code == 403:
        response_403 = CreateKnowledgeBaseDocumentResponse403.from_dict(
            response.json()
        )

        return response_403

    if response.status_code == 429:
        response_429 = CreateKnowledgeBaseDocumentResponse429.from_dict(
            response.json()
        )

        return response_429

    if response.status_code == 500:
        response_500 = CreateKnowledgeBaseDocumentResponse500.from_dict(
            response.json()
        )

        return response_500

    if response.status_code == 503:
        response_503 = CreateKnowledgeBaseDocumentResponse503.from_dict(
            response.json()
        )

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    CreateKnowledgeBaseDocumentResponse400
    | CreateKnowledgeBaseDocumentResponse401
    | CreateKnowledgeBaseDocumentResponse403
    | CreateKnowledgeBaseDocumentResponse429
    | CreateKnowledgeBaseDocumentResponse500
    | CreateKnowledgeBaseDocumentResponse503
    | KnowledgeBaseDocument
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
    body: CreateKnowledgeBaseDocumentBody,
) -> Response[
    CreateKnowledgeBaseDocumentResponse400
    | CreateKnowledgeBaseDocumentResponse401
    | CreateKnowledgeBaseDocumentResponse403
    | CreateKnowledgeBaseDocumentResponse429
    | CreateKnowledgeBaseDocumentResponse500
    | CreateKnowledgeBaseDocumentResponse503
    | KnowledgeBaseDocument
]:
    """Upload a knowledge base document

     Uploads a file as `multipart/form-data` and indexes it so agents can search it.

    Args:
        body (CreateKnowledgeBaseDocumentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateKnowledgeBaseDocumentResponse400 | CreateKnowledgeBaseDocumentResponse401 | CreateKnowledgeBaseDocumentResponse403 | CreateKnowledgeBaseDocumentResponse429 | CreateKnowledgeBaseDocumentResponse500 | CreateKnowledgeBaseDocumentResponse503 | KnowledgeBaseDocument]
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
    body: CreateKnowledgeBaseDocumentBody,
) -> (
    CreateKnowledgeBaseDocumentResponse400
    | CreateKnowledgeBaseDocumentResponse401
    | CreateKnowledgeBaseDocumentResponse403
    | CreateKnowledgeBaseDocumentResponse429
    | CreateKnowledgeBaseDocumentResponse500
    | CreateKnowledgeBaseDocumentResponse503
    | KnowledgeBaseDocument
    | None
):
    """Upload a knowledge base document

     Uploads a file as `multipart/form-data` and indexes it so agents can search it.

    Args:
        body (CreateKnowledgeBaseDocumentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateKnowledgeBaseDocumentResponse400 | CreateKnowledgeBaseDocumentResponse401 | CreateKnowledgeBaseDocumentResponse403 | CreateKnowledgeBaseDocumentResponse429 | CreateKnowledgeBaseDocumentResponse500 | CreateKnowledgeBaseDocumentResponse503 | KnowledgeBaseDocument
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateKnowledgeBaseDocumentBody,
) -> Response[
    CreateKnowledgeBaseDocumentResponse400
    | CreateKnowledgeBaseDocumentResponse401
    | CreateKnowledgeBaseDocumentResponse403
    | CreateKnowledgeBaseDocumentResponse429
    | CreateKnowledgeBaseDocumentResponse500
    | CreateKnowledgeBaseDocumentResponse503
    | KnowledgeBaseDocument
]:
    """Upload a knowledge base document

     Uploads a file as `multipart/form-data` and indexes it so agents can search it.

    Args:
        body (CreateKnowledgeBaseDocumentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateKnowledgeBaseDocumentResponse400 | CreateKnowledgeBaseDocumentResponse401 | CreateKnowledgeBaseDocumentResponse403 | CreateKnowledgeBaseDocumentResponse429 | CreateKnowledgeBaseDocumentResponse500 | CreateKnowledgeBaseDocumentResponse503 | KnowledgeBaseDocument]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateKnowledgeBaseDocumentBody,
) -> (
    CreateKnowledgeBaseDocumentResponse400
    | CreateKnowledgeBaseDocumentResponse401
    | CreateKnowledgeBaseDocumentResponse403
    | CreateKnowledgeBaseDocumentResponse429
    | CreateKnowledgeBaseDocumentResponse500
    | CreateKnowledgeBaseDocumentResponse503
    | KnowledgeBaseDocument
    | None
):
    """Upload a knowledge base document

     Uploads a file as `multipart/form-data` and indexes it so agents can search it.

    Args:
        body (CreateKnowledgeBaseDocumentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateKnowledgeBaseDocumentResponse400 | CreateKnowledgeBaseDocumentResponse401 | CreateKnowledgeBaseDocumentResponse403 | CreateKnowledgeBaseDocumentResponse429 | CreateKnowledgeBaseDocumentResponse500 | CreateKnowledgeBaseDocumentResponse503 | KnowledgeBaseDocument
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
