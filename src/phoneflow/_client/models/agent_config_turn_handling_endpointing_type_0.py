from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import Literal, cast


T = TypeVar("T", bound="AgentConfigTurnHandlingEndpointingType0")


@_attrs_define
class AgentConfigTurnHandlingEndpointingType0:
    """
    Attributes:
        mode (Literal['fixed']):
        min_delay (int):
        max_delay (int):
    """

    mode: Literal["fixed"]
    min_delay: int
    max_delay: int

    def to_dict(self) -> dict[str, Any]:
        mode = self.mode

        min_delay = self.min_delay

        max_delay = self.max_delay

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "mode": mode,
                "minDelay": min_delay,
                "maxDelay": max_delay,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        mode = cast(Literal["fixed"], d.pop("mode"))
        if mode != "fixed":
            raise ValueError(f"mode must match const 'fixed', got '{mode}'")

        min_delay = d.pop("minDelay")

        max_delay = d.pop("maxDelay")

        agent_config_turn_handling_endpointing_type_0 = cls(
            mode=mode,
            min_delay=min_delay,
            max_delay=max_delay,
        )

        return agent_config_turn_handling_endpointing_type_0
