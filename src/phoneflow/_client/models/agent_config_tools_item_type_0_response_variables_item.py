from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="AgentConfigToolsItemType0ResponseVariablesItem")


@_attrs_define
class AgentConfigToolsItemType0ResponseVariablesItem:
    """
    Attributes:
        name (str):
        path (str):
    """

    name: str
    path: str

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        path = self.path

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "path": path,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        path = d.pop("path")

        agent_config_tools_item_type_0_response_variables_item = cls(
            name=name,
            path=path,
        )

        return agent_config_tools_item_type_0_response_variables_item
