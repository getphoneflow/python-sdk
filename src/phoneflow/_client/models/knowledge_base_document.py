from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.knowledge_base_document_status import (
    check_knowledge_base_document_status,
)
from ..models.knowledge_base_document_status import KnowledgeBaseDocumentStatus
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="KnowledgeBaseDocument")


@_attrs_define
class KnowledgeBaseDocument:
    """
    Attributes:
        id (UUID): Document ID Example: 7f3a1c9e-4b2d-4e6f-8a0c-1d5b9e7f2a63.
        name (str): File name of the upload Example: pricing.pdf.
        status (KnowledgeBaseDocumentStatus): Agents can search the document once indexing finishes and it is `ready`
            Example: ready.
        content_type (str): MIME type of the file Example: application/pdf.
        byte_size (int): Size in bytes Example: 482133.
        created_at (datetime.datetime): When the document was uploaded Example: 2026-11-02T09:30:00.000Z.
        updated_at (datetime.datetime): When the document status last changed Example: 2026-11-02T09:30:41.000Z.
    """

    id: UUID
    name: str
    status: KnowledgeBaseDocumentStatus
    content_type: str
    byte_size: int
    created_at: datetime.datetime
    updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        status: str = self.status

        content_type = self.content_type

        byte_size = self.byte_size

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "status": status,
                "contentType": content_type,
                "byteSize": byte_size,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        status = check_knowledge_base_document_status(d.pop("status"))

        content_type = d.pop("contentType")

        byte_size = d.pop("byteSize")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        knowledge_base_document = cls(
            id=id,
            name=name,
            status=status,
            content_type=content_type,
            byte_size=byte_size,
            created_at=created_at,
            updated_at=updated_at,
        )

        return knowledge_base_document
