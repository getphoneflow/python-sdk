from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from uuid import UUID


T = TypeVar("T", bound="DeleteAgentResponse200")


@_attrs_define
class DeleteAgentResponse200:
    """
    Attributes:
        id (UUID): Agent ID Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.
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

        delete_agent_response_200 = cls(
            id=id,
        )

        return delete_agent_response_200
