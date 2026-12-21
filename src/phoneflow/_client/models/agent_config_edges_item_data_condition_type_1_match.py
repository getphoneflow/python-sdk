from typing import Literal

AgentConfigEdgesItemDataConditionType1Match = Literal["all", "any"]

AGENT_CONFIG_EDGES_ITEM_DATA_CONDITION_TYPE_1_MATCH_VALUES: set[
    AgentConfigEdgesItemDataConditionType1Match
] = {
    "all",
    "any",
}


def check_agent_config_edges_item_data_condition_type_1_match(
    value: str,
) -> AgentConfigEdgesItemDataConditionType1Match:
    if value in AGENT_CONFIG_EDGES_ITEM_DATA_CONDITION_TYPE_1_MATCH_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AGENT_CONFIG_EDGES_ITEM_DATA_CONDITION_TYPE_1_MATCH_VALUES!r}"
    )
