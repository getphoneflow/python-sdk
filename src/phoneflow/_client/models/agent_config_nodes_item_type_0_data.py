from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.agent_config_nodes_item_type_0_data_start_speaker import (
    AgentConfigNodesItemType0DataStartSpeaker,
)
from ..models.agent_config_nodes_item_type_0_data_start_speaker import (
    check_agent_config_nodes_item_type_0_data_start_speaker,
)
from typing import cast


T = TypeVar("T", bound="AgentConfigNodesItemType0Data")


@_attrs_define
class AgentConfigNodesItemType0Data:
    """
    Attributes:
        name (str):
        start_speaker (AgentConfigNodesItemType0DataStartSpeaker):
    """

    name: str
    start_speaker: AgentConfigNodesItemType0DataStartSpeaker

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        start_speaker: str = self.start_speaker

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "startSpeaker": start_speaker,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        start_speaker = check_agent_config_nodes_item_type_0_data_start_speaker(
            d.pop("startSpeaker")
        )

        agent_config_nodes_item_type_0_data = cls(
            name=name,
            start_speaker=start_speaker,
        )

        return agent_config_nodes_item_type_0_data
