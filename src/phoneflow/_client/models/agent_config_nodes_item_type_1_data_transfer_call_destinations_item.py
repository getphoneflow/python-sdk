from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar(
    "T", bound="AgentConfigNodesItemType1DataTransferCallDestinationsItem"
)


@_attrs_define
class AgentConfigNodesItemType1DataTransferCallDestinationsItem:
    """
    Attributes:
        number (str):
        condition (str):
    """

    number: str
    condition: str

    def to_dict(self) -> dict[str, Any]:
        number = self.number

        condition = self.condition

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "number": number,
                "condition": condition,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        number = d.pop("number")

        condition = d.pop("condition")

        agent_config_nodes_item_type_1_data_transfer_call_destinations_item = (
            cls(
                number=number,
                condition=condition,
            )
        )

        return (
            agent_config_nodes_item_type_1_data_transfer_call_destinations_item
        )
