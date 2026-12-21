from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from typing import Literal, cast

if TYPE_CHECKING:
    from ..models.agent_config_nodes_item_type_4_data import (
        AgentConfigNodesItemType4Data,
    )
    from ..models.agent_config_nodes_item_type_4_position import (
        AgentConfigNodesItemType4Position,
    )


T = TypeVar("T", bound="AgentConfigNodesItemType4")


@_attrs_define
class AgentConfigNodesItemType4:
    """
    Attributes:
        id (str):
        type_ (Literal['transfer_call']):
        position (AgentConfigNodesItemType4Position):
        data (AgentConfigNodesItemType4Data):
    """

    id: str
    type_: Literal["transfer_call"]
    position: AgentConfigNodesItemType4Position
    data: AgentConfigNodesItemType4Data
    additional_properties: dict[str, Any] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_config_nodes_item_type_4_data import (
            AgentConfigNodesItemType4Data,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_4_position import (
            AgentConfigNodesItemType4Position,
        )  # noqa: PLC0415

        id = self.id

        type_ = self.type_

        position = self.position.to_dict()

        data = self.data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "type": type_,
                "position": position,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_config_nodes_item_type_4_data import (
            AgentConfigNodesItemType4Data,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_4_position import (
            AgentConfigNodesItemType4Position,
        )  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        type_ = cast(Literal["transfer_call"], d.pop("type"))
        if type_ != "transfer_call":
            raise ValueError(
                f"type must match const 'transfer_call', got '{type_}'"
            )

        position = AgentConfigNodesItemType4Position.from_dict(
            d.pop("position")
        )

        data = AgentConfigNodesItemType4Data.from_dict(d.pop("data"))

        agent_config_nodes_item_type_4 = cls(
            id=id,
            type_=type_,
            position=position,
            data=data,
        )

        agent_config_nodes_item_type_4.additional_properties = d
        return agent_config_nodes_item_type_4

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
