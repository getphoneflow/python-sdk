from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import Literal, cast


T = TypeVar("T", bound="DownloadKnowledgeBaseDocumentResponse500")


@_attrs_define
class DownloadKnowledgeBaseDocumentResponse500:
    """
    Attributes:
        error (Literal['Internal Server Error']):
    """

    error: Literal["Internal Server Error"]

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
        error = cast(Literal["Internal Server Error"], d.pop("error"))
        if error != "Internal Server Error":
            raise ValueError(
                f"error must match const 'Internal Server Error', got '{error}'"
            )

        download_knowledge_base_document_response_500 = cls(
            error=error,
        )

        return download_knowledge_base_document_response_500
