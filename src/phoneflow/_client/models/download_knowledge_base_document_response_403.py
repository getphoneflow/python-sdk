from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import Literal, cast


T = TypeVar("T", bound="DownloadKnowledgeBaseDocumentResponse403")


@_attrs_define
class DownloadKnowledgeBaseDocumentResponse403:
    """
    Attributes:
        error (Literal['API key lacks the required permissions']):
    """

    error: Literal["API key lacks the required permissions"]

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
        error = cast(
            Literal["API key lacks the required permissions"], d.pop("error")
        )
        if error != "API key lacks the required permissions":
            raise ValueError(
                f"error must match const 'API key lacks the required permissions', got '{error}'"
            )

        download_knowledge_base_document_response_403 = cls(
            error=error,
        )

        return download_knowledge_base_document_response_403
