from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.agent_config_edges_item_data_condition_type_1_conditions_item_operator import (
    AgentConfigEdgesItemDataConditionType1ConditionsItemOperator,
)
from ..models.agent_config_edges_item_data_condition_type_1_conditions_item_operator import (
    check_agent_config_edges_item_data_condition_type_1_conditions_item_operator,
)
from ..types import UNSET, Unset
from typing import cast


T = TypeVar("T", bound="AgentConfigEdgesItemDataConditionType1ConditionsItem")


@_attrs_define
class AgentConfigEdgesItemDataConditionType1ConditionsItem:
    """
    Attributes:
        variable (str):
        operator (AgentConfigEdgesItemDataConditionType1ConditionsItemOperator):
        value (str | Unset):
    """

    variable: str
    operator: AgentConfigEdgesItemDataConditionType1ConditionsItemOperator
    value: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        variable = self.variable

        operator: str = self.operator

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "variable": variable,
                "operator": operator,
            }
        )
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        variable = d.pop("variable")

        operator = check_agent_config_edges_item_data_condition_type_1_conditions_item_operator(
            d.pop("operator")
        )

        value = d.pop("value", UNSET)

        agent_config_edges_item_data_condition_type_1_conditions_item = cls(
            variable=variable,
            operator=operator,
            value=value,
        )

        return agent_config_edges_item_data_condition_type_1_conditions_item
