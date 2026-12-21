from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import Literal, cast


T = TypeVar("T", bound="DeleteCallExtractionResponse404")


@_attrs_define
class DeleteCallExtractionResponse404:
    """
    Attributes:
        error (Literal['Call extraction not found']):
    """

    error: Literal["Call extraction not found"]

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
        error = cast(Literal["Call extraction not found"], d.pop("error"))
        if error != "Call extraction not found":
            raise ValueError(
                f"error must match const 'Call extraction not found', got '{error}'"
            )

        delete_call_extraction_response_404 = cls(
            error=error,
        )

        return delete_call_extraction_response_404
