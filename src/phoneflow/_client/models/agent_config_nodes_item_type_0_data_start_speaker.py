from typing import Literal

AgentConfigNodesItemType0DataStartSpeaker = Literal["agent", "user"]

AGENT_CONFIG_NODES_ITEM_TYPE_0_DATA_START_SPEAKER_VALUES: set[
    AgentConfigNodesItemType0DataStartSpeaker
] = {
    "agent",
    "user",
}


def check_agent_config_nodes_item_type_0_data_start_speaker(
    value: str,
) -> AgentConfigNodesItemType0DataStartSpeaker:
    if value in AGENT_CONFIG_NODES_ITEM_TYPE_0_DATA_START_SPEAKER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AGENT_CONFIG_NODES_ITEM_TYPE_0_DATA_START_SPEAKER_VALUES!r}"
    )
