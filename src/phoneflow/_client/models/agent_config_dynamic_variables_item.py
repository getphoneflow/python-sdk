from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset


T = TypeVar("T", bound="AgentConfigDynamicVariablesItem")


@_attrs_define
class AgentConfigDynamicVariablesItem:
    """
    Attributes:
        key (str):
        default_value (str | Unset):
    """

    key: str
    default_value: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        default_value = self.default_value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
            }
        )
        if default_value is not UNSET:
            field_dict["defaultValue"] = default_value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        default_value = d.pop("defaultValue", UNSET)

        agent_config_dynamic_variables_item = cls(
            key=key,
            default_value=default_value,
        )

        return agent_config_dynamic_variables_item
