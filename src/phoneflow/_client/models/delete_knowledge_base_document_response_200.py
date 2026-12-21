from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from uuid import UUID


T = TypeVar("T", bound="DeleteKnowledgeBaseDocumentResponse200")


@_attrs_define
class DeleteKnowledgeBaseDocumentResponse200:
    """
    Attributes:
        id (UUID): Document ID Example: 7f3a1c9e-4b2d-4e6f-8a0c-1d5b9e7f2a63.
    """

    id: UUID

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        delete_knowledge_base_document_response_200 = cls(
            id=id,
        )

        return delete_knowledge_base_document_response_200
