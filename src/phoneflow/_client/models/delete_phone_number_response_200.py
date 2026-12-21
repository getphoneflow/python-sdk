from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from uuid import UUID


T = TypeVar("T", bound="DeletePhoneNumberResponse200")


@_attrs_define
class DeletePhoneNumberResponse200:
    """
    Attributes:
        id (UUID): Phone number ID Example: 2d7f9b3c-6a1e-4c8d-9f2b-5e0a7c3d1b46.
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

        delete_phone_number_response_200 = cls(
            id=id,
        )

        return delete_phone_number_response_200
