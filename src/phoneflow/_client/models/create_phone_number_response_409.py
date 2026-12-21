from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import Literal, cast


T = TypeVar("T", bound="CreatePhoneNumberResponse409")


@_attrs_define
class CreatePhoneNumberResponse409:
    """
    Attributes:
        error (Literal['Phone number already exists']):
    """

    error: Literal["Phone number already exists"]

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
        error = cast(Literal["Phone number already exists"], d.pop("error"))
        if error != "Phone number already exists":
            raise ValueError(
                f"error must match const 'Phone number already exists', got '{error}'"
            )

        create_phone_number_response_409 = cls(
            error=error,
        )

        return create_phone_number_response_409
