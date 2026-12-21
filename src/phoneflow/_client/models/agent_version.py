from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
    from ..models.agent_config import AgentConfig


T = TypeVar("T", bound="AgentVersion")


@_attrs_define
class AgentVersion:
    """
    Attributes:
        id (UUID): Agent version ID Example: 6c2a8e14-93b7-4d0f-a5e2-0c7f4b9d1e38.
        agent_id (UUID): ID of the agent the version belongs to Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.
        number (int): Sequential version number, starting at 1 Example: 3.
        name (None | str): Optional label for the version Example: Holiday hours.
        description (None | str): Optional notes about what changed Example: Adds the December opening hours.
        published_at (datetime.datetime): When the version was published Example: 2026-11-20T16:45:12.000Z.
        created_at (datetime.datetime): When the version was created Example: 2026-11-20T16:45:12.000Z.
        config (AgentConfig): Conversation flow of the agent: speech-to-text, LLM and text-to-speech models, turn
            handling, call settings, global prompt, dynamic variables, tools, and the nodes and edges of the flow. Example:
            {'stt': {'model': 'assemblyai/assemblyai-stt-3-7-realtime-agent', 'language': 'en', 'keyterms': [], 'prompt':
            '', 'mode': 'balanced', 'vadThreshold': 0.5, 'minTurnSilence': 0, 'maxTurnSilence': 3000,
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

    id: UUID
    agent_id: UUID
    number: int
    name: None | str
    description: None | str
    published_at: datetime.datetime
    created_at: datetime.datetime
    config: AgentConfig
    additional_properties: dict[str, Any] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_config import AgentConfig  # noqa: PLC0415

        id = str(self.id)

        agent_id = str(self.agent_id)

        number = self.number

        name: None | str
        name = self.name

        description: None | str
        description = self.description

        published_at = self.published_at.isoformat()

        created_at = self.created_at.isoformat()

        config = self.config.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "agentId": agent_id,
                "number": number,
                "name": name,
                "description": description,
                "publishedAt": published_at,
                "createdAt": created_at,
                "config": config,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_config import AgentConfig  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        agent_id = UUID(d.pop("agentId"))

        number = d.pop("number")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        published_at = datetime.datetime.fromisoformat(d.pop("publishedAt"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        config = AgentConfig.from_dict(d.pop("config"))

        agent_version = cls(
            id=id,
            agent_id=agent_id,
            number=number,
            name=name,
            description=description,
            published_at=published_at,
            created_at=created_at,
            config=config,
        )

        agent_version.additional_properties = d
        return agent_version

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
