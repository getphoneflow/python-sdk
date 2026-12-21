from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
    from ..models.agent_config_edges_item_data_condition_type_0 import (
        AgentConfigEdgesItemDataConditionType0,
    )
    from ..models.agent_config_edges_item_data_condition_type_1 import (
        AgentConfigEdgesItemDataConditionType1,
    )
    from ..models.agent_config_edges_item_data_condition_type_2 import (
        AgentConfigEdgesItemDataConditionType2,
    )


T = TypeVar("T", bound="AgentConfigEdgesItemData")


@_attrs_define
class AgentConfigEdgesItemData:
    """
    Attributes:
        condition (AgentConfigEdgesItemDataConditionType0 | AgentConfigEdgesItemDataConditionType1 |
            AgentConfigEdgesItemDataConditionType2):
    """

    condition: (
        AgentConfigEdgesItemDataConditionType0
        | AgentConfigEdgesItemDataConditionType1
        | AgentConfigEdgesItemDataConditionType2
    )
    additional_properties: dict[str, Any] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_config_edges_item_data_condition_type_0 import (
            AgentConfigEdgesItemDataConditionType0,
        )  # noqa: PLC0415
        from ..models.agent_config_edges_item_data_condition_type_1 import (
            AgentConfigEdgesItemDataConditionType1,
        )  # noqa: PLC0415
        from ..models.agent_config_edges_item_data_condition_type_2 import (
            AgentConfigEdgesItemDataConditionType2,
        )  # noqa: PLC0415

        condition: dict[str, Any]
        if isinstance(self.condition, AgentConfigEdgesItemDataConditionType0):
            condition = self.condition.to_dict()
        elif isinstance(self.condition, AgentConfigEdgesItemDataConditionType1):
            condition = self.condition.to_dict()
        else:
            condition = self.condition.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "condition": condition,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_config_edges_item_data_condition_type_0 import (
            AgentConfigEdgesItemDataConditionType0,
        )  # noqa: PLC0415
        from ..models.agent_config_edges_item_data_condition_type_1 import (
            AgentConfigEdgesItemDataConditionType1,
        )  # noqa: PLC0415
        from ..models.agent_config_edges_item_data_condition_type_2 import (
            AgentConfigEdgesItemDataConditionType2,
        )  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_condition(
            data: object,
        ) -> (
            AgentConfigEdgesItemDataConditionType0
            | AgentConfigEdgesItemDataConditionType1
            | AgentConfigEdgesItemDataConditionType2
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                condition_type_0 = (
                    AgentConfigEdgesItemDataConditionType0.from_dict(data)
                )

                return condition_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                condition_type_1 = (
                    AgentConfigEdgesItemDataConditionType1.from_dict(data)
                )

                return condition_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            condition_type_2 = AgentConfigEdgesItemDataConditionType2.from_dict(
                data
            )

            return condition_type_2

        condition = _parse_condition(d.pop("condition"))

        agent_config_edges_item_data = cls(
            condition=condition,
        )

        agent_config_edges_item_data.additional_properties = d
        return agent_config_edges_item_data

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
