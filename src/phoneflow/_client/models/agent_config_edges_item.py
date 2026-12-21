from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
    from ..models.agent_config_edges_item_data import AgentConfigEdgesItemData


T = TypeVar("T", bound="AgentConfigEdgesItem")


@_attrs_define
class AgentConfigEdgesItem:
    """
    Attributes:
        id (str):
        source (str):
        target (str):
        data (AgentConfigEdgesItemData):
    """

    id: str
    source: str
    target: str
    data: AgentConfigEdgesItemData
    additional_properties: dict[str, Any] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_config_edges_item_data import (
            AgentConfigEdgesItemData,
        )  # noqa: PLC0415

        id = self.id

        source = self.source

        target = self.target

        data = self.data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "source": source,
                "target": target,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_config_edges_item_data import (
            AgentConfigEdgesItemData,
        )  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        source = d.pop("source")

        target = d.pop("target")

        data = AgentConfigEdgesItemData.from_dict(d.pop("data"))

        agent_config_edges_item = cls(
            id=id,
            source=source,
            target=target,
            data=data,
        )

        agent_config_edges_item.additional_properties = d
        return agent_config_edges_item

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
