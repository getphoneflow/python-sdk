from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.agent_config_tools_item_type_0_parameters_item_type import (
    AgentConfigToolsItemType0ParametersItemType,
)
from ..models.agent_config_tools_item_type_0_parameters_item_type import (
    check_agent_config_tools_item_type_0_parameters_item_type,
)
from typing import cast


T = TypeVar("T", bound="AgentConfigToolsItemType0ParametersItem")


@_attrs_define
class AgentConfigToolsItemType0ParametersItem:
    """
    Attributes:
        name (str):
        type_ (AgentConfigToolsItemType0ParametersItemType):
        description (str):
        required (bool):
    """

    name: str
    type_: AgentConfigToolsItemType0ParametersItemType
    description: str
    required: bool

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_: str = self.type_

        description = self.description

        required = self.required

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "type": type_,
                "description": description,
                "required": required,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        type_ = check_agent_config_tools_item_type_0_parameters_item_type(
            d.pop("type")
        )

        description = d.pop("description")

        required = d.pop("required")

        agent_config_tools_item_type_0_parameters_item = cls(
            name=name,
            type_=type_,
            description=description,
            required=required,
        )

        return agent_config_tools_item_type_0_parameters_item
