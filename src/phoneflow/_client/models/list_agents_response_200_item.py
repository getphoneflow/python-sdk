from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="ListAgentsResponse200Item")


@_attrs_define
class ListAgentsResponse200Item:
    """
    Attributes:
        id (UUID): Agent ID Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.
        name (str): Name of the agent Example: Appointment booking.
        created_at (datetime.datetime): When the agent was created Example: 2026-11-02T09:30:00.000Z.
        updated_at (datetime.datetime): When the agent was last updated Example: 2026-11-20T16:45:12.000Z.
    """

    id: UUID
    name: str
    created_at: datetime.datetime
    updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        list_agents_response_200_item = cls(
            id=id,
            name=name,
            created_at=created_at,
            updated_at=updated_at,
        )

        return list_agents_response_200_item
