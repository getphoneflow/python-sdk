from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import Literal, cast


T = TypeVar("T", bound="UpdatePhoneNumberResponse502")


@_attrs_define
class UpdatePhoneNumberResponse502:
    """
    Attributes:
        error (Literal['Failed to set up inbound calls']):
    """

    error: Literal["Failed to set up inbound calls"]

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
        error = cast(Literal["Failed to set up inbound calls"], d.pop("error"))
        if error != "Failed to set up inbound calls":
            raise ValueError(
                f"error must match const 'Failed to set up inbound calls', got '{error}'"
            )

        update_phone_number_response_502 = cls(
            error=error,
        )

        return update_phone_number_response_502
