from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.agent_config_background_audio_sound import (
    AgentConfigBackgroundAudioSound,
)
from ..models.agent_config_background_audio_sound import (
    check_agent_config_background_audio_sound,
)
from typing import cast


T = TypeVar("T", bound="AgentConfigBackgroundAudio")


@_attrs_define
class AgentConfigBackgroundAudio:
    """
    Attributes:
        sound (AgentConfigBackgroundAudioSound):
        volume (float):
    """

    sound: AgentConfigBackgroundAudioSound
    volume: float

    def to_dict(self) -> dict[str, Any]:
        sound: str = self.sound

        volume = self.volume

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "sound": sound,
                "volume": volume,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sound = check_agent_config_background_audio_sound(d.pop("sound"))

        volume = d.pop("volume")

        agent_config_background_audio = cls(
            sound=sound,
            volume=volume,
        )

        return agent_config_background_audio
