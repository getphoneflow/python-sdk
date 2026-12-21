from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="AgentConfigTurnHandlingPreemptiveGenerationType1")


@_attrs_define
class AgentConfigTurnHandlingPreemptiveGenerationType1:
    """
    Attributes:
        enabled (bool):
        preemptive_tts (bool):
        max_speech_duration (int):
        max_retries (int):
    """

    enabled: bool
    preemptive_tts: bool
    max_speech_duration: int
    max_retries: int

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        preemptive_tts = self.preemptive_tts

        max_speech_duration = self.max_speech_duration

        max_retries = self.max_retries

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "enabled": enabled,
                "preemptiveTts": preemptive_tts,
                "maxSpeechDuration": max_speech_duration,
                "maxRetries": max_retries,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        preemptive_tts = d.pop("preemptiveTts")

        max_speech_duration = d.pop("maxSpeechDuration")

        max_retries = d.pop("maxRetries")

        agent_config_turn_handling_preemptive_generation_type_1 = cls(
            enabled=enabled,
            preemptive_tts=preemptive_tts,
            max_speech_duration=max_speech_duration,
            max_retries=max_retries,
        )

        return agent_config_turn_handling_preemptive_generation_type_1
