from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.agent_config_edges_item_data_condition_type_1_match import (
    AgentConfigEdgesItemDataConditionType1Match,
)
from ..models.agent_config_edges_item_data_condition_type_1_match import (
    check_agent_config_edges_item_data_condition_type_1_match,
)
from typing import cast
from typing import Literal, cast

if TYPE_CHECKING:
    from ..models.agent_config_edges_item_data_condition_type_1_conditions_item import (
        AgentConfigEdgesItemDataConditionType1ConditionsItem,
    )


T = TypeVar("T", bound="AgentConfigEdgesItemDataConditionType1")


@_attrs_define
class AgentConfigEdgesItemDataConditionType1:
    """
    Attributes:
        type_ (Literal['expression']):
        match (AgentConfigEdgesItemDataConditionType1Match):
        conditions (list[AgentConfigEdgesItemDataConditionType1ConditionsItem]):
    """

    type_: Literal["expression"]
    match: AgentConfigEdgesItemDataConditionType1Match
    conditions: list[AgentConfigEdgesItemDataConditionType1ConditionsItem]

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_config_edges_item_data_condition_type_1_conditions_item import (
            AgentConfigEdgesItemDataConditionType1ConditionsItem,
        )  # noqa: PLC0415

        type_ = self.type_

        match: str = self.match

        conditions = []
        for conditions_item_data in self.conditions:
            conditions_item = conditions_item_data.to_dict()
            conditions.append(conditions_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "match": match,
                "conditions": conditions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_config_edges_item_data_condition_type_1_conditions_item import (
            AgentConfigEdgesItemDataConditionType1ConditionsItem,
        )  # noqa: PLC0415

        d = dict(src_dict)
        type_ = cast(Literal["expression"], d.pop("type"))
        if type_ != "expression":
            raise ValueError(
                f"type must match const 'expression', got '{type_}'"
            )

        match = check_agent_config_edges_item_data_condition_type_1_match(
            d.pop("match")
        )

        conditions = []
        _conditions = d.pop("conditions")
        for conditions_item_data in _conditions:
            conditions_item = (
                AgentConfigEdgesItemDataConditionType1ConditionsItem.from_dict(
                    conditions_item_data
                )
            )

            conditions.append(conditions_item)

        agent_config_edges_item_data_condition_type_1 = cls(
            type_=type_,
            match=match,
            conditions=conditions,
        )

        return agent_config_edges_item_data_condition_type_1
