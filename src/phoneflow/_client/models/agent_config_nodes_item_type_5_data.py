from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="AgentConfigNodesItemType5Data")


@_attrs_define
class AgentConfigNodesItemType5Data:
    """
    Attributes:
        name (str):
        digits (str):
        delay_ms (int):
    """

    name: str
    digits: str
    delay_ms: int

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        digits = self.digits

        delay_ms = self.delay_ms

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "digits": digits,
                "delayMs": delay_ms,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        digits = d.pop("digits")

        delay_ms = d.pop("delayMs")

        agent_config_nodes_item_type_5_data = cls(
            name=name,
            digits=digits,
            delay_ms=delay_ms,
        )

        return agent_config_nodes_item_type_5_data
