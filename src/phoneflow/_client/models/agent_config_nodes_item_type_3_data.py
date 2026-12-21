from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="AgentConfigNodesItemType3Data")


@_attrs_define
class AgentConfigNodesItemType3Data:
    """
    Attributes:
        name (str):
        tool_id (str):
    """

    name: str
    tool_id: str

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        tool_id = self.tool_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "toolId": tool_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        tool_id = d.pop("toolId")

        agent_config_nodes_item_type_3_data = cls(
            name=name,
            tool_id=tool_id,
        )

        return agent_config_nodes_item_type_3_data
