from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_call_extraction_response_404_error import (
    check_update_call_extraction_response_404_error,
)
from ..models.update_call_extraction_response_404_error import (
    UpdateCallExtractionResponse404Error,
)
from typing import cast


T = TypeVar("T", bound="UpdateCallExtractionResponse404")


@_attrs_define
class UpdateCallExtractionResponse404:
    """
    Attributes:
        error (UpdateCallExtractionResponse404Error):
    """

    error: UpdateCallExtractionResponse404Error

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
        error = check_update_call_extraction_response_404_error(d.pop("error"))

        update_call_extraction_response_404 = cls(
            error=error,
        )

        return update_call_extraction_response_404
