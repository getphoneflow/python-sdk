from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.download_knowledge_base_document_response_400 import (
    DownloadKnowledgeBaseDocumentResponse400,
)
from ...models.download_knowledge_base_document_response_401 import (
    DownloadKnowledgeBaseDocumentResponse401,
)
from ...models.download_knowledge_base_document_response_403 import (
    DownloadKnowledgeBaseDocumentResponse403,
)
from ...models.download_knowledge_base_document_response_404 import (
    DownloadKnowledgeBaseDocumentResponse404,
)
from ...models.download_knowledge_base_document_response_429 import (
    DownloadKnowledgeBaseDocumentResponse429,
)
from ...models.download_knowledge_base_document_response_500 import (
    DownloadKnowledgeBaseDocumentResponse500,
)
from ...models.download_knowledge_base_document_response_503 import (
    DownloadKnowledgeBaseDocumentResponse503,
)
from ...types import File, FileTypes
from io import BytesIO
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/knowledge-base/documents/{id}/file".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    DownloadKnowledgeBaseDocumentResponse400
    | DownloadKnowledgeBaseDocumentResponse401
    | DownloadKnowledgeBaseDocumentResponse403
    | DownloadKnowledgeBaseDocumentResponse404
    | DownloadKnowledgeBaseDocumentResponse429
    | DownloadKnowledgeBaseDocumentResponse500
    | DownloadKnowledgeBaseDocumentResponse503
    | File
    | None
):
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.content))

        return response_200

    if response.status_code == 400:
        response_400 = DownloadKnowledgeBaseDocumentResponse400.from_dict(
            response.json()
        )

        return response_400

    if response.status_code == 401:
        response_401 = DownloadKnowledgeBaseDocumentResponse401.from_dict(
            response.json()
        )

        return response_401

    if response.status_code == 403:
        response_403 = DownloadKnowledgeBaseDocumentResponse403.from_dict(
            response.json()
        )

        return response_403

    if response.status_code == 404:
        response_404 = DownloadKnowledgeBaseDocumentResponse404.from_dict(
            response.json()
        )

        return response_404

    if response.status_code == 429:
        response_429 = DownloadKnowledgeBaseDocumentResponse429.from_dict(
            response.json()
        )

        return response_429

    if response.status_code == 500:
        response_500 = DownloadKnowledgeBaseDocumentResponse500.from_dict(
            response.json()
        )

        return response_500

    if response.status_code == 503:
        response_503 = DownloadKnowledgeBaseDocumentResponse503.from_dict(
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
    DownloadKnowledgeBaseDocumentResponse400
    | DownloadKnowledgeBaseDocumentResponse401
    | DownloadKnowledgeBaseDocumentResponse403
    | DownloadKnowledgeBaseDocumentResponse404
    | DownloadKnowledgeBaseDocumentResponse429
    | DownloadKnowledgeBaseDocumentResponse500
    | DownloadKnowledgeBaseDocumentResponse503
    | File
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
    DownloadKnowledgeBaseDocumentResponse400
    | DownloadKnowledgeBaseDocumentResponse401
    | DownloadKnowledgeBaseDocumentResponse403
    | DownloadKnowledgeBaseDocumentResponse404
    | DownloadKnowledgeBaseDocumentResponse429
    | DownloadKnowledgeBaseDocumentResponse500
    | DownloadKnowledgeBaseDocumentResponse503
    | File
]:
    """Download a knowledge base document

     Returns the uploaded file.

    Args:
        id (UUID):  Example: 7f3a1c9e-4b2d-4e6f-8a0c-1d5b9e7f2a63.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DownloadKnowledgeBaseDocumentResponse400 | DownloadKnowledgeBaseDocumentResponse401 | DownloadKnowledgeBaseDocumentResponse403 | DownloadKnowledgeBaseDocumentResponse404 | DownloadKnowledgeBaseDocumentResponse429 | DownloadKnowledgeBaseDocumentResponse500 | DownloadKnowledgeBaseDocumentResponse503 | File]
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
    DownloadKnowledgeBaseDocumentResponse400
    | DownloadKnowledgeBaseDocumentResponse401
    | DownloadKnowledgeBaseDocumentResponse403
    | DownloadKnowledgeBaseDocumentResponse404
    | DownloadKnowledgeBaseDocumentResponse429
    | DownloadKnowledgeBaseDocumentResponse500
    | DownloadKnowledgeBaseDocumentResponse503
    | File
    | None
):
    """Download a knowledge base document

     Returns the uploaded file.

    Args:
        id (UUID):  Example: 7f3a1c9e-4b2d-4e6f-8a0c-1d5b9e7f2a63.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DownloadKnowledgeBaseDocumentResponse400 | DownloadKnowledgeBaseDocumentResponse401 | DownloadKnowledgeBaseDocumentResponse403 | DownloadKnowledgeBaseDocumentResponse404 | DownloadKnowledgeBaseDocumentResponse429 | DownloadKnowledgeBaseDocumentResponse500 | DownloadKnowledgeBaseDocumentResponse503 | File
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
    DownloadKnowledgeBaseDocumentResponse400
    | DownloadKnowledgeBaseDocumentResponse401
    | DownloadKnowledgeBaseDocumentResponse403
    | DownloadKnowledgeBaseDocumentResponse404
    | DownloadKnowledgeBaseDocumentResponse429
    | DownloadKnowledgeBaseDocumentResponse500
    | DownloadKnowledgeBaseDocumentResponse503
    | File
]:
    """Download a knowledge base document

     Returns the uploaded file.

    Args:
        id (UUID):  Example: 7f3a1c9e-4b2d-4e6f-8a0c-1d5b9e7f2a63.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DownloadKnowledgeBaseDocumentResponse400 | DownloadKnowledgeBaseDocumentResponse401 | DownloadKnowledgeBaseDocumentResponse403 | DownloadKnowledgeBaseDocumentResponse404 | DownloadKnowledgeBaseDocumentResponse429 | DownloadKnowledgeBaseDocumentResponse500 | DownloadKnowledgeBaseDocumentResponse503 | File]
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
    DownloadKnowledgeBaseDocumentResponse400
    | DownloadKnowledgeBaseDocumentResponse401
    | DownloadKnowledgeBaseDocumentResponse403
    | DownloadKnowledgeBaseDocumentResponse404
    | DownloadKnowledgeBaseDocumentResponse429
    | DownloadKnowledgeBaseDocumentResponse500
    | DownloadKnowledgeBaseDocumentResponse503
    | File
    | None
):
    """Download a knowledge base document

     Returns the uploaded file.

    Args:
        id (UUID):  Example: 7f3a1c9e-4b2d-4e6f-8a0c-1d5b9e7f2a63.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DownloadKnowledgeBaseDocumentResponse400 | DownloadKnowledgeBaseDocumentResponse401 | DownloadKnowledgeBaseDocumentResponse403 | DownloadKnowledgeBaseDocumentResponse404 | DownloadKnowledgeBaseDocumentResponse429 | DownloadKnowledgeBaseDocumentResponse500 | DownloadKnowledgeBaseDocumentResponse503 | File
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
