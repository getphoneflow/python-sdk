from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
    from ..models.agent_config_background_audio import (
        AgentConfigBackgroundAudio,
    )
    from ..models.agent_config_call import AgentConfigCall
    from ..models.agent_config_dynamic_variables_item import (
        AgentConfigDynamicVariablesItem,
    )
    from ..models.agent_config_edges_item import AgentConfigEdgesItem
    from ..models.agent_config_llm import AgentConfigLlm
    from ..models.agent_config_nodes_item_type_0 import (
        AgentConfigNodesItemType0,
    )
    from ..models.agent_config_nodes_item_type_1 import (
        AgentConfigNodesItemType1,
    )
    from ..models.agent_config_nodes_item_type_2 import (
        AgentConfigNodesItemType2,
    )
    from ..models.agent_config_nodes_item_type_3 import (
        AgentConfigNodesItemType3,
    )
    from ..models.agent_config_nodes_item_type_4 import (
        AgentConfigNodesItemType4,
    )
    from ..models.agent_config_nodes_item_type_5 import (
        AgentConfigNodesItemType5,
    )
    from ..models.agent_config_nodes_item_type_6 import (
        AgentConfigNodesItemType6,
    )
    from ..models.agent_config_stt import AgentConfigStt
    from ..models.agent_config_tools_item_type_0 import (
        AgentConfigToolsItemType0,
    )
    from ..models.agent_config_tts import AgentConfigTts
    from ..models.agent_config_turn_handling import AgentConfigTurnHandling


T = TypeVar("T", bound="AgentConfig")


@_attrs_define
class AgentConfig:
    """Conversation flow of the agent: speech-to-text, LLM and text-to-speech models, turn handling, call settings, global
    prompt, dynamic variables, tools, and the nodes and edges of the flow.

        Example:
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
                {'condition': {'type': 'prompt', 'prompt': 'Conversation completed'}}}]}

        Attributes:
            stt (AgentConfigStt):
            llm (AgentConfigLlm):
            tts (AgentConfigTts):
            turn_handling (AgentConfigTurnHandling):
            call (AgentConfigCall):
            global_prompt (str):
            timezone (str):
            dynamic_variables (list[AgentConfigDynamicVariablesItem]):
            tools (list[AgentConfigToolsItemType0]):
            nodes (list[AgentConfigNodesItemType0 | AgentConfigNodesItemType1 | AgentConfigNodesItemType2 |
                AgentConfigNodesItemType3 | AgentConfigNodesItemType4 | AgentConfigNodesItemType5 | AgentConfigNodesItemType6]):
            edges (list[AgentConfigEdgesItem]):
            background_audio (AgentConfigBackgroundAudio | Unset):
    """

    stt: AgentConfigStt
    llm: AgentConfigLlm
    tts: AgentConfigTts
    turn_handling: AgentConfigTurnHandling
    call: AgentConfigCall
    global_prompt: str
    timezone: str
    dynamic_variables: list[AgentConfigDynamicVariablesItem]
    tools: list[AgentConfigToolsItemType0]
    nodes: list[
        AgentConfigNodesItemType0
        | AgentConfigNodesItemType1
        | AgentConfigNodesItemType2
        | AgentConfigNodesItemType3
        | AgentConfigNodesItemType4
        | AgentConfigNodesItemType5
        | AgentConfigNodesItemType6
    ]
    edges: list[AgentConfigEdgesItem]
    background_audio: AgentConfigBackgroundAudio | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_config_background_audio import (
            AgentConfigBackgroundAudio,
        )  # noqa: PLC0415
        from ..models.agent_config_call import AgentConfigCall  # noqa: PLC0415
        from ..models.agent_config_dynamic_variables_item import (
            AgentConfigDynamicVariablesItem,
        )  # noqa: PLC0415
        from ..models.agent_config_edges_item import AgentConfigEdgesItem  # noqa: PLC0415
        from ..models.agent_config_llm import AgentConfigLlm  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_0 import (
            AgentConfigNodesItemType0,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_1 import (
            AgentConfigNodesItemType1,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_2 import (
            AgentConfigNodesItemType2,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_3 import (
            AgentConfigNodesItemType3,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_4 import (
            AgentConfigNodesItemType4,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_5 import (
            AgentConfigNodesItemType5,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_6 import (
            AgentConfigNodesItemType6,
        )  # noqa: PLC0415
        from ..models.agent_config_stt import AgentConfigStt  # noqa: PLC0415
        from ..models.agent_config_tools_item_type_0 import (
            AgentConfigToolsItemType0,
        )  # noqa: PLC0415
        from ..models.agent_config_tts import AgentConfigTts  # noqa: PLC0415
        from ..models.agent_config_turn_handling import AgentConfigTurnHandling  # noqa: PLC0415

        stt = self.stt.to_dict()

        llm = self.llm.to_dict()

        tts = self.tts.to_dict()

        turn_handling = self.turn_handling.to_dict()

        call = self.call.to_dict()

        global_prompt = self.global_prompt

        timezone = self.timezone

        dynamic_variables = []
        for dynamic_variables_item_data in self.dynamic_variables:
            dynamic_variables_item = dynamic_variables_item_data.to_dict()
            dynamic_variables.append(dynamic_variables_item)

        tools = []
        for tools_item_data in self.tools:
            tools_item: dict[str, Any]
            if isinstance(tools_item_data, AgentConfigToolsItemType0):
                tools_item = tools_item_data.to_dict()

            tools.append(tools_item)

        nodes = []
        for nodes_item_data in self.nodes:
            nodes_item: dict[str, Any]
            if isinstance(nodes_item_data, AgentConfigNodesItemType0):
                nodes_item = nodes_item_data.to_dict()
            elif isinstance(nodes_item_data, AgentConfigNodesItemType1):
                nodes_item = nodes_item_data.to_dict()
            elif isinstance(nodes_item_data, AgentConfigNodesItemType2):
                nodes_item = nodes_item_data.to_dict()
            elif isinstance(nodes_item_data, AgentConfigNodesItemType3):
                nodes_item = nodes_item_data.to_dict()
            elif isinstance(nodes_item_data, AgentConfigNodesItemType4):
                nodes_item = nodes_item_data.to_dict()
            elif isinstance(nodes_item_data, AgentConfigNodesItemType5):
                nodes_item = nodes_item_data.to_dict()
            else:
                nodes_item = nodes_item_data.to_dict()

            nodes.append(nodes_item)

        edges = []
        for edges_item_data in self.edges:
            edges_item = edges_item_data.to_dict()
            edges.append(edges_item)

        background_audio: dict[str, Any] | Unset = UNSET
        if not isinstance(self.background_audio, Unset):
            background_audio = self.background_audio.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "stt": stt,
                "llm": llm,
                "tts": tts,
                "turnHandling": turn_handling,
                "call": call,
                "globalPrompt": global_prompt,
                "timezone": timezone,
                "dynamicVariables": dynamic_variables,
                "tools": tools,
                "nodes": nodes,
                "edges": edges,
            }
        )
        if background_audio is not UNSET:
            field_dict["backgroundAudio"] = background_audio

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_config_background_audio import (
            AgentConfigBackgroundAudio,
        )  # noqa: PLC0415
        from ..models.agent_config_call import AgentConfigCall  # noqa: PLC0415
        from ..models.agent_config_dynamic_variables_item import (
            AgentConfigDynamicVariablesItem,
        )  # noqa: PLC0415
        from ..models.agent_config_edges_item import AgentConfigEdgesItem  # noqa: PLC0415
        from ..models.agent_config_llm import AgentConfigLlm  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_0 import (
            AgentConfigNodesItemType0,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_1 import (
            AgentConfigNodesItemType1,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_2 import (
            AgentConfigNodesItemType2,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_3 import (
            AgentConfigNodesItemType3,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_4 import (
            AgentConfigNodesItemType4,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_5 import (
            AgentConfigNodesItemType5,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_6 import (
            AgentConfigNodesItemType6,
        )  # noqa: PLC0415
        from ..models.agent_config_stt import AgentConfigStt  # noqa: PLC0415
        from ..models.agent_config_tools_item_type_0 import (
            AgentConfigToolsItemType0,
        )  # noqa: PLC0415
        from ..models.agent_config_tts import AgentConfigTts  # noqa: PLC0415
        from ..models.agent_config_turn_handling import AgentConfigTurnHandling  # noqa: PLC0415

        d = dict(src_dict)
        stt = AgentConfigStt.from_dict(d.pop("stt"))

        llm = AgentConfigLlm.from_dict(d.pop("llm"))

        tts = AgentConfigTts.from_dict(d.pop("tts"))

        turn_handling = AgentConfigTurnHandling.from_dict(d.pop("turnHandling"))

        call = AgentConfigCall.from_dict(d.pop("call"))

        global_prompt = d.pop("globalPrompt")

        timezone = d.pop("timezone")

        dynamic_variables = []
        _dynamic_variables = d.pop("dynamicVariables")
        for dynamic_variables_item_data in _dynamic_variables:
            dynamic_variables_item = AgentConfigDynamicVariablesItem.from_dict(
                dynamic_variables_item_data
            )

            dynamic_variables.append(dynamic_variables_item)

        tools = []
        _tools = d.pop("tools")
        for tools_item_data in _tools:

            def _parse_tools_item(data: object) -> AgentConfigToolsItemType0:
                if not isinstance(data, dict):
                    raise TypeError()
                tools_item_type_0 = AgentConfigToolsItemType0.from_dict(data)

                return tools_item_type_0

            tools_item = _parse_tools_item(tools_item_data)

            tools.append(tools_item)

        nodes = []
        _nodes = d.pop("nodes")
        for nodes_item_data in _nodes:

            def _parse_nodes_item(
                data: object,
            ) -> (
                AgentConfigNodesItemType0
                | AgentConfigNodesItemType1
                | AgentConfigNodesItemType2
                | AgentConfigNodesItemType3
                | AgentConfigNodesItemType4
                | AgentConfigNodesItemType5
                | AgentConfigNodesItemType6
            ):
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    nodes_item_type_0 = AgentConfigNodesItemType0.from_dict(
                        data
                    )

                    return nodes_item_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    nodes_item_type_1 = AgentConfigNodesItemType1.from_dict(
                        data
                    )

                    return nodes_item_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    nodes_item_type_2 = AgentConfigNodesItemType2.from_dict(
                        data
                    )

                    return nodes_item_type_2
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    nodes_item_type_3 = AgentConfigNodesItemType3.from_dict(
                        data
                    )

                    return nodes_item_type_3
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    nodes_item_type_4 = AgentConfigNodesItemType4.from_dict(
                        data
                    )

                    return nodes_item_type_4
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    nodes_item_type_5 = AgentConfigNodesItemType5.from_dict(
                        data
                    )

                    return nodes_item_type_5
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                nodes_item_type_6 = AgentConfigNodesItemType6.from_dict(data)

                return nodes_item_type_6

            nodes_item = _parse_nodes_item(nodes_item_data)

            nodes.append(nodes_item)

        edges = []
        _edges = d.pop("edges")
        for edges_item_data in _edges:
            edges_item = AgentConfigEdgesItem.from_dict(edges_item_data)

            edges.append(edges_item)

        _background_audio = d.pop("backgroundAudio", UNSET)
        background_audio: AgentConfigBackgroundAudio | Unset
        if isinstance(_background_audio, Unset):
            background_audio = UNSET
        else:
            background_audio = AgentConfigBackgroundAudio.from_dict(
                _background_audio
            )

        agent_config = cls(
            stt=stt,
            llm=llm,
            tts=tts,
            turn_handling=turn_handling,
            call=call,
            global_prompt=global_prompt,
            timezone=timezone,
            dynamic_variables=dynamic_variables,
            tools=tools,
            nodes=nodes,
            edges=edges,
            background_audio=background_audio,
        )

        agent_config.additional_properties = d
        return agent_config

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
