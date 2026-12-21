from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from typing import Literal, cast

if TYPE_CHECKING:
    from ..models.agent_config_nodes_item_type_6_data import (
        AgentConfigNodesItemType6Data,
    )
    from ..models.agent_config_nodes_item_type_6_position import (
        AgentConfigNodesItemType6Position,
    )


T = TypeVar("T", bound="AgentConfigNodesItemType6")


@_attrs_define
class AgentConfigNodesItemType6:
    """
    Attributes:
        id (str):
        type_ (Literal['end']):
        position (AgentConfigNodesItemType6Position):
        data (AgentConfigNodesItemType6Data):
    """

    id: str
    type_: Literal["end"]
    position: AgentConfigNodesItemType6Position
    data: AgentConfigNodesItemType6Data
    additional_properties: dict[str, Any] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_config_nodes_item_type_6_data import (
            AgentConfigNodesItemType6Data,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_6_position import (
            AgentConfigNodesItemType6Position,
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
        from ..models.agent_config_nodes_item_type_6_data import (
            AgentConfigNodesItemType6Data,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_6_position import (
            AgentConfigNodesItemType6Position,
        )  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        type_ = cast(Literal["end"], d.pop("type"))
        if type_ != "end":
            raise ValueError(f"type must match const 'end', got '{type_}'")

        position = AgentConfigNodesItemType6Position.from_dict(
            d.pop("position")
        )

        data = AgentConfigNodesItemType6Data.from_dict(d.pop("data"))

        agent_config_nodes_item_type_6 = cls(
            id=id,
            type_=type_,
            position=position,
            data=data,
        )

        agent_config_nodes_item_type_6.additional_properties = d
        return agent_config_nodes_item_type_6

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
