from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
    from ..models.agent_config import AgentConfig


T = TypeVar("T", bound="UpdateAgentBody")


@_attrs_define
class UpdateAgentBody:
    """
    Attributes:
        name (str | Unset): Name of the agent Example: Appointment booking.
        config (AgentConfig | Unset): Conversation flow of the agent: speech-to-text, LLM and text-to-speech models,
            turn handling, call settings, global prompt, dynamic variables, tools, and the nodes and edges of the flow.
            Example: {'stt': {'model': 'assemblyai/assemblyai-stt-3-7-realtime-agent', 'language': 'en', 'keyterms': [],
            'prompt': '', 'mode': 'balanced', 'vadThreshold': 0.5, 'minTurnSilence': 0, 'maxTurnSilence': 3000,
            'endOfTurnConfidenceThreshold': 0.5, 'agentContextCarryover': False, 'voiceFocus': 'near-field',
            'voiceFocusThreshold': 0.5, 'diarize': False}, 'llm': {'model': 'hopper/gemma-4-31b', 'temperature': 0,
            'maxTokens': 4096, 'toolChoice': 'auto'}, 'tts': {'model': 'fishaudio/s3-pro', 'voice':
            '3b480f554a5b4ab9a6bc62d6ebd7c98a', 'latencyMode': 'balanced', 'speed': 1, 'volume': 0, 'temperature': 0.7,
            'topP': 0.7}, 'turnHandling': {'turnDetection': 'stt', 'endpointing': {'mode': 'fixed', 'minDelay': 500,
            'maxDelay': 3000}, 'preemptiveGeneration': {'enabled': True, 'preemptiveTts': False, 'maxSpeechDuration': 10000,
            'maxRetries': 3}, 'interruption': {'enabled': True, 'discardAudioIfUninterruptible': True, 'minDuration': 500,
            'minWords': 0, 'falseInterruptionTimeout': 2000, 'resumeFalseInterruption': True}}, 'call': {'maxDurationSec':
            1800, 'idleTimeoutSec': 10, 'maxIdleMessages': 2, 'endOnSilenceSec': 300}, 'globalPrompt': 'You are a helpful
            assistant', 'timezone': 'America/New_York', 'dynamicVariables': [], 'tools': [], 'nodes': [{'id': 'start',
            'type': 'start', 'position': {'x': 0, 'y': 0}, 'data': {'name': 'Start', 'startSpeaker': 'agent'}}, {'id':
            'conversation', 'type': 'conversation', 'position': {'x': 0, 'y': 150}, 'data': {'name': 'Conversation',
            'prompt': 'Greet the user and ask how you can help'}}, {'id': 'end', 'type': 'end', 'position': {'x': 0, 'y':
            370}, 'data': {'name': 'End'}}], 'edges': [{'id': 'start-edge', 'source': 'start', 'target': 'conversation',
            'data': {'condition': {'type': 'always'}}}, {'id': 'edge', 'source': 'conversation', 'target': 'end', 'data':
            {'condition': {'type': 'prompt', 'prompt': 'Conversation completed'}}}]}.
    """

    name: str | Unset = UNSET
    config: AgentConfig | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_config import AgentConfig  # noqa: PLC0415

        name = self.name

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if config is not UNSET:
            field_dict["config"] = config

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_config import AgentConfig  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        _config = d.pop("config", UNSET)
        config: AgentConfig | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = AgentConfig.from_dict(_config)

        update_agent_body = cls(
            name=name,
            config=config,
        )

        update_agent_body.additional_properties = d
        return update_agent_body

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
