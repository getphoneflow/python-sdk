from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import Literal, cast


T = TypeVar("T", bound="CreateCallResponse422")


@_attrs_define
class CreateCallResponse422:
    """
    Attributes:
        error (Literal['Phone number has no SIP connection']):
    """

    error: Literal["Phone number has no SIP connection"]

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
            Literal["Phone number has no SIP connection"], d.pop("error")
        )
        if error != "Phone number has no SIP connection":
            raise ValueError(
                f"error must match const 'Phone number has no SIP connection', got '{error}'"
            )

        create_call_response_422 = cls(
            error=error,
        )

        return create_call_response_422
