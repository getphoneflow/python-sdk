from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="ListAgentVersionsResponse200Item")


@_attrs_define
class ListAgentVersionsResponse200Item:
    """
    Attributes:
        id (UUID): Agent version ID Example: 6c2a8e14-93b7-4d0f-a5e2-0c7f4b9d1e38.
        agent_id (UUID): ID of the agent the version belongs to Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.
        number (int): Sequential version number, starting at 1 Example: 3.
        name (None | str): Optional label for the version Example: Holiday hours.
        description (None | str): Optional notes about what changed Example: Adds the December opening hours.
        published_at (datetime.datetime): When the version was published Example: 2026-11-20T16:45:12.000Z.
        created_at (datetime.datetime): When the version was created Example: 2026-11-20T16:45:12.000Z.
    """

    id: UUID
    agent_id: UUID
    number: int
    name: None | str
    description: None | str
    published_at: datetime.datetime
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        agent_id = str(self.agent_id)

        number = self.number

        name: None | str
        name = self.name

        description: None | str
        description = self.description

        published_at = self.published_at.isoformat()

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "agentId": agent_id,
                "number": number,
                "name": name,
                "description": description,
                "publishedAt": published_at,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        agent_id = UUID(d.pop("agentId"))

        number = d.pop("number")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        published_at = datetime.datetime.fromisoformat(d.pop("publishedAt"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        list_agent_versions_response_200_item = cls(
            id=id,
            agent_id=agent_id,
            number=number,
            name=name,
            description=description,
            published_at=published_at,
            created_at=created_at,
        )

        return list_agent_versions_response_200_item
