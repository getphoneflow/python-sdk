from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from uuid import UUID


T = TypeVar("T", bound="DeleteCallExtractionResponse200")


@_attrs_define
class DeleteCallExtractionResponse200:
    """
    Attributes:
        id (UUID): Call extraction ID Example: 5b1e9d3f-7a2c-4f8e-a6d0-9c3b7e1f5a28.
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

        delete_call_extraction_response_200 = cls(
            id=id,
        )

        return delete_call_extraction_response_200
