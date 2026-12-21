from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
    from ..models.agent_config_nodes_item_type_1_data_transfer_call_destinations_item import (
        AgentConfigNodesItemType1DataTransferCallDestinationsItem,
    )


T = TypeVar("T", bound="AgentConfigNodesItemType1DataTransferCall")


@_attrs_define
class AgentConfigNodesItemType1DataTransferCall:
    """
    Attributes:
        destinations (list[AgentConfigNodesItemType1DataTransferCallDestinationsItem]):
    """

    destinations: list[
        AgentConfigNodesItemType1DataTransferCallDestinationsItem
    ]

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_config_nodes_item_type_1_data_transfer_call_destinations_item import (
            AgentConfigNodesItemType1DataTransferCallDestinationsItem,
        )  # noqa: PLC0415

        destinations = []
        for destinations_item_data in self.destinations:
            destinations_item = destinations_item_data.to_dict()
            destinations.append(destinations_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "destinations": destinations,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_config_nodes_item_type_1_data_transfer_call_destinations_item import (
            AgentConfigNodesItemType1DataTransferCallDestinationsItem,
        )  # noqa: PLC0415

        d = dict(src_dict)
        destinations = []
        _destinations = d.pop("destinations")
        for destinations_item_data in _destinations:
            destinations_item = AgentConfigNodesItemType1DataTransferCallDestinationsItem.from_dict(
                destinations_item_data
            )

            destinations.append(destinations_item)

        agent_config_nodes_item_type_1_data_transfer_call = cls(
            destinations=destinations,
        )

        return agent_config_nodes_item_type_1_data_transfer_call
