from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_knowledge_base_document_response_401_error import (
    check_get_knowledge_base_document_response_401_error,
)
from ..models.get_knowledge_base_document_response_401_error import (
    GetKnowledgeBaseDocumentResponse401Error,
)
from typing import cast


T = TypeVar("T", bound="GetKnowledgeBaseDocumentResponse401")


@_attrs_define
class GetKnowledgeBaseDocumentResponse401:
    """
    Attributes:
        error (GetKnowledgeBaseDocumentResponse401Error):
    """

    error: GetKnowledgeBaseDocumentResponse401Error

    def to_dict(self) -> dict[str, Any]:
        error: str = self.error

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "error": error,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        error = check_get_knowledge_base_document_response_401_error(
            d.pop("error")
        )

        get_knowledge_base_document_response_401 = cls(
            error=error,
        )

        return get_knowledge_base_document_response_401
