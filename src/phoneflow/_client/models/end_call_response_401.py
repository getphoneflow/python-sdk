from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_call_response_401_error import (
    check_end_call_response_401_error,
)
from ..models.end_call_response_401_error import EndCallResponse401Error
from typing import cast


T = TypeVar("T", bound="EndCallResponse401")


@_attrs_define
class EndCallResponse401:
    """
    Attributes:
        error (EndCallResponse401Error):
    """

    error: EndCallResponse401Error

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
        error = check_end_call_response_401_error(d.pop("error"))

        end_call_response_401 = cls(
            error=error,
        )

        return end_call_response_401
