from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_knowledge_base_document_response_200 import (
    DeleteKnowledgeBaseDocumentResponse200,
)
from ...models.delete_knowledge_base_document_response_400 import (
    DeleteKnowledgeBaseDocumentResponse400,
)
from ...models.delete_knowledge_base_document_response_401 import (
    DeleteKnowledgeBaseDocumentResponse401,
)
from ...models.delete_knowledge_base_document_response_403 import (
    DeleteKnowledgeBaseDocumentResponse403,
)
from ...models.delete_knowledge_base_document_response_404 import (
    DeleteKnowledgeBaseDocumentResponse404,
)
from ...models.delete_knowledge_base_document_response_429 import (
    DeleteKnowledgeBaseDocumentResponse429,
)
from ...models.delete_knowledge_base_document_response_500 import (
    DeleteKnowledgeBaseDocumentResponse500,
)
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/knowledge-base/documents/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    DeleteKnowledgeBaseDocumentResponse200
    | DeleteKnowledgeBaseDocumentResponse400
    | DeleteKnowledgeBaseDocumentResponse401
    | DeleteKnowledgeBaseDocumentResponse403
    | DeleteKnowledgeBaseDocumentResponse404
    | DeleteKnowledgeBaseDocumentResponse429
    | DeleteKnowledgeBaseDocumentResponse500
    | None
):
    if response.status_code == 200:
        response_200 = DeleteKnowledgeBaseDocumentResponse200.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = DeleteKnowledgeBaseDocumentResponse400.from_dict(
            response.json()
        )

        return response_400

    if response.status_code == 401:
        response_401 = DeleteKnowledgeBaseDocumentResponse401.from_dict(
            response.json()
        )

        return response_401

    if response.status_code == 403:
        response_403 = DeleteKnowledgeBaseDocumentResponse403.from_dict(
            response.json()
        )

        return response_403

    if response.status_code == 404:
        response_404 = DeleteKnowledgeBaseDocumentResponse404.from_dict(
            response.json()
        )

        return response_404

    if response.status_code == 429:
        response_429 = DeleteKnowledgeBaseDocumentResponse429.from_dict(
            response.json()
        )

        return response_429

    if response.status_code == 500:
        response_500 = DeleteKnowledgeBaseDocumentResponse500.from_dict(
            response.json()
        )

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    DeleteKnowledgeBaseDocumentResponse200
    | DeleteKnowledgeBaseDocumentResponse400
    | DeleteKnowledgeBaseDocumentResponse401
    | DeleteKnowledgeBaseDocumentResponse403
    | DeleteKnowledgeBaseDocumentResponse404
    | DeleteKnowledgeBaseDocumentResponse429
    | DeleteKnowledgeBaseDocumentResponse500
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
    DeleteKnowledgeBaseDocumentResponse200
    | DeleteKnowledgeBaseDocumentResponse400
    | DeleteKnowledgeBaseDocumentResponse401
    | DeleteKnowledgeBaseDocumentResponse403
    | DeleteKnowledgeBaseDocumentResponse404
    | DeleteKnowledgeBaseDocumentResponse429
    | DeleteKnowledgeBaseDocumentResponse500
]:
    """Delete a knowledge base document

     Deletes the document and removes it from the search index.

    Args:
        id (UUID):  Example: 7f3a1c9e-4b2d-4e6f-8a0c-1d5b9e7f2a63.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteKnowledgeBaseDocumentResponse200 | DeleteKnowledgeBaseDocumentResponse400 | DeleteKnowledgeBaseDocumentResponse401 | DeleteKnowledgeBaseDocumentResponse403 | DeleteKnowledgeBaseDocumentResponse404 | DeleteKnowledgeBaseDocumentResponse429 | DeleteKnowledgeBaseDocumentResponse500]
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
    DeleteKnowledgeBaseDocumentResponse200
    | DeleteKnowledgeBaseDocumentResponse400
    | DeleteKnowledgeBaseDocumentResponse401
    | DeleteKnowledgeBaseDocumentResponse403
    | DeleteKnowledgeBaseDocumentResponse404
    | DeleteKnowledgeBaseDocumentResponse429
    | DeleteKnowledgeBaseDocumentResponse500
    | None
):
    """Delete a knowledge base document

     Deletes the document and removes it from the search index.

    Args:
        id (UUID):  Example: 7f3a1c9e-4b2d-4e6f-8a0c-1d5b9e7f2a63.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteKnowledgeBaseDocumentResponse200 | DeleteKnowledgeBaseDocumentResponse400 | DeleteKnowledgeBaseDocumentResponse401 | DeleteKnowledgeBaseDocumentResponse403 | DeleteKnowledgeBaseDocumentResponse404 | DeleteKnowledgeBaseDocumentResponse429 | DeleteKnowledgeBaseDocumentResponse500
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
    DeleteKnowledgeBaseDocumentResponse200
    | DeleteKnowledgeBaseDocumentResponse400
    | DeleteKnowledgeBaseDocumentResponse401
    | DeleteKnowledgeBaseDocumentResponse403
    | DeleteKnowledgeBaseDocumentResponse404
    | DeleteKnowledgeBaseDocumentResponse429
    | DeleteKnowledgeBaseDocumentResponse500
]:
    """Delete a knowledge base document

     Deletes the document and removes it from the search index.

    Args:
        id (UUID):  Example: 7f3a1c9e-4b2d-4e6f-8a0c-1d5b9e7f2a63.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteKnowledgeBaseDocumentResponse200 | DeleteKnowledgeBaseDocumentResponse400 | DeleteKnowledgeBaseDocumentResponse401 | DeleteKnowledgeBaseDocumentResponse403 | DeleteKnowledgeBaseDocumentResponse404 | DeleteKnowledgeBaseDocumentResponse429 | DeleteKnowledgeBaseDocumentResponse500]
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
    DeleteKnowledgeBaseDocumentResponse200
    | DeleteKnowledgeBaseDocumentResponse400
    | DeleteKnowledgeBaseDocumentResponse401
    | DeleteKnowledgeBaseDocumentResponse403
    | DeleteKnowledgeBaseDocumentResponse404
    | DeleteKnowledgeBaseDocumentResponse429
    | DeleteKnowledgeBaseDocumentResponse500
    | None
):
    """Delete a knowledge base document

     Deletes the document and removes it from the search index.

    Args:
        id (UUID):  Example: 7f3a1c9e-4b2d-4e6f-8a0c-1d5b9e7f2a63.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteKnowledgeBaseDocumentResponse200 | DeleteKnowledgeBaseDocumentResponse400 | DeleteKnowledgeBaseDocumentResponse401 | DeleteKnowledgeBaseDocumentResponse403 | DeleteKnowledgeBaseDocumentResponse404 | DeleteKnowledgeBaseDocumentResponse429 | DeleteKnowledgeBaseDocumentResponse500
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
