from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="AgentConfigNodesItemType1DataIvrNavigation")


@_attrs_define
class AgentConfigNodesItemType1DataIvrNavigation:
    """
    Attributes:
        description (str):
    """

    description: str

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "description": description,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description")

        agent_config_nodes_item_type_1_data_ivr_navigation = cls(
            description=description,
        )

        return agent_config_nodes_item_type_1_data_ivr_navigation
