from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="AgentConfigTurnHandlingInterruptionType1")


@_attrs_define
class AgentConfigTurnHandlingInterruptionType1:
    """
    Attributes:
        enabled (bool):
        discard_audio_if_uninterruptible (bool):
        min_duration (int):
        min_words (int):
        false_interruption_timeout (int):
        resume_false_interruption (bool):
    """

    enabled: bool
    discard_audio_if_uninterruptible: bool
    min_duration: int
    min_words: int
    false_interruption_timeout: int
    resume_false_interruption: bool

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        discard_audio_if_uninterruptible = self.discard_audio_if_uninterruptible

        min_duration = self.min_duration

        min_words = self.min_words

        false_interruption_timeout = self.false_interruption_timeout

        resume_false_interruption = self.resume_false_interruption

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "enabled": enabled,
                "discardAudioIfUninterruptible": discard_audio_if_uninterruptible,
                "minDuration": min_duration,
                "minWords": min_words,
                "falseInterruptionTimeout": false_interruption_timeout,
                "resumeFalseInterruption": resume_false_interruption,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        discard_audio_if_uninterruptible = d.pop(
            "discardAudioIfUninterruptible"
        )

        min_duration = d.pop("minDuration")

        min_words = d.pop("minWords")

        false_interruption_timeout = d.pop("falseInterruptionTimeout")

        resume_false_interruption = d.pop("resumeFalseInterruption")

        agent_config_turn_handling_interruption_type_1 = cls(
            enabled=enabled,
            discard_audio_if_uninterruptible=discard_audio_if_uninterruptible,
            min_duration=min_duration,
            min_words=min_words,
            false_interruption_timeout=false_interruption_timeout,
            resume_false_interruption=resume_false_interruption,
        )

        return agent_config_turn_handling_interruption_type_1
