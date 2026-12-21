from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="AgentConfigCall")


@_attrs_define
class AgentConfigCall:
    """
    Attributes:
        max_duration_sec (int):
        idle_timeout_sec (int):
        max_idle_messages (int):
        end_on_silence_sec (int):
    """

    max_duration_sec: int
    idle_timeout_sec: int
    max_idle_messages: int
    end_on_silence_sec: int

    def to_dict(self) -> dict[str, Any]:
        max_duration_sec = self.max_duration_sec

        idle_timeout_sec = self.idle_timeout_sec

        max_idle_messages = self.max_idle_messages

        end_on_silence_sec = self.end_on_silence_sec

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "maxDurationSec": max_duration_sec,
                "idleTimeoutSec": idle_timeout_sec,
                "maxIdleMessages": max_idle_messages,
                "endOnSilenceSec": end_on_silence_sec,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        max_duration_sec = d.pop("maxDurationSec")

        idle_timeout_sec = d.pop("idleTimeoutSec")

        max_idle_messages = d.pop("maxIdleMessages")

        end_on_silence_sec = d.pop("endOnSilenceSec")

        agent_config_call = cls(
            max_duration_sec=max_duration_sec,
            idle_timeout_sec=idle_timeout_sec,
            max_idle_messages=max_idle_messages,
            end_on_silence_sec=end_on_silence_sec,
        )

        return agent_config_call
