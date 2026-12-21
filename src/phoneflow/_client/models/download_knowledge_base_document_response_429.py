from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import Literal, cast


T = TypeVar("T", bound="DownloadKnowledgeBaseDocumentResponse429")


@_attrs_define
class DownloadKnowledgeBaseDocumentResponse429:
    """
    Attributes:
        error (Literal['Too many requests']):
    """

    error: Literal["Too many requests"]

    def to_dict(self) -> dict[str, Any]:
        error = self.error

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
        error = cast(Literal["Too many requests"], d.pop("error"))
        if error != "Too many requests":
            raise ValueError(
                f"error must match const 'Too many requests', got '{error}'"
            )

        download_knowledge_base_document_response_429 = cls(
            error=error,
        )

        return download_knowledge_base_document_response_429
