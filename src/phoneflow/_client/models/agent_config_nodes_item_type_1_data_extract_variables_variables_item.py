from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.agent_config_nodes_item_type_1_data_extract_variables_variables_item_type import (
    AgentConfigNodesItemType1DataExtractVariablesVariablesItemType,
)
from ..models.agent_config_nodes_item_type_1_data_extract_variables_variables_item_type import (
    check_agent_config_nodes_item_type_1_data_extract_variables_variables_item_type,
)
from typing import cast


T = TypeVar(
    "T", bound="AgentConfigNodesItemType1DataExtractVariablesVariablesItem"
)


@_attrs_define
class AgentConfigNodesItemType1DataExtractVariablesVariablesItem:
    """
    Attributes:
        key (str):
        type_ (AgentConfigNodesItemType1DataExtractVariablesVariablesItemType):
        description (str):
    """

    key: str
    type_: AgentConfigNodesItemType1DataExtractVariablesVariablesItemType
    description: str

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        type_: str = self.type_

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "type": type_,
                "description": description,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        type_ = check_agent_config_nodes_item_type_1_data_extract_variables_variables_item_type(
            d.pop("type")
        )

        description = d.pop("description")

        agent_config_nodes_item_type_1_data_extract_variables_variables_item = (
            cls(
                key=key,
                type_=type_,
                description=description,
            )
        )

        return (
            agent_config_nodes_item_type_1_data_extract_variables_variables_item
        )
