from typing import Literal

AgentConfigNodesItemType1DataExtractVariablesVariablesItemType = Literal[
    "boolean", "number", "string"
]

AGENT_CONFIG_NODES_ITEM_TYPE_1_DATA_EXTRACT_VARIABLES_VARIABLES_ITEM_TYPE_VALUES: set[
    AgentConfigNodesItemType1DataExtractVariablesVariablesItemType
] = {
    "boolean",
    "number",
    "string",
}


def check_agent_config_nodes_item_type_1_data_extract_variables_variables_item_type(
    value: str,
) -> AgentConfigNodesItemType1DataExtractVariablesVariablesItemType:
    if (
        value
        in AGENT_CONFIG_NODES_ITEM_TYPE_1_DATA_EXTRACT_VARIABLES_VARIABLES_ITEM_TYPE_VALUES
    ):
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AGENT_CONFIG_NODES_ITEM_TYPE_1_DATA_EXTRACT_VARIABLES_VARIABLES_ITEM_TYPE_VALUES!r}"
    )
