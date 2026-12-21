from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="AgentConfigNodesItemType4Data")


@_attrs_define
class AgentConfigNodesItemType4Data:
    """
    Attributes:
        name (str):
        destination (str):
        timeout_sec (int):
    """

    name: str
    destination: str
    timeout_sec: int

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        destination = self.destination

        timeout_sec = self.timeout_sec

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "destination": destination,
                "timeoutSec": timeout_sec,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        destination = d.pop("destination")

        timeout_sec = d.pop("timeoutSec")

        agent_config_nodes_item_type_4_data = cls(
            name=name,
            destination=destination,
            timeout_sec=timeout_sec,
        )

        return agent_config_nodes_item_type_4_data
