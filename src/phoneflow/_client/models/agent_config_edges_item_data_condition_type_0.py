from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import Literal, cast


T = TypeVar("T", bound="AgentConfigEdgesItemDataConditionType0")


@_attrs_define
class AgentConfigEdgesItemDataConditionType0:
    """
    Attributes:
        type_ (Literal['prompt']):
        prompt (str):
    """

    type_: Literal["prompt"]
    prompt: str

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        prompt = self.prompt

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "prompt": prompt,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = cast(Literal["prompt"], d.pop("type"))
        if type_ != "prompt":
            raise ValueError(f"type must match const 'prompt', got '{type_}'")

        prompt = d.pop("prompt")

        agent_config_edges_item_data_condition_type_0 = cls(
            type_=type_,
            prompt=prompt,
        )

        return agent_config_edges_item_data_condition_type_0
