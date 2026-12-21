from typing import Literal

AgentConfigToolsItemType0ParametersItemType = Literal[
    "boolean", "number", "string"
]

AGENT_CONFIG_TOOLS_ITEM_TYPE_0_PARAMETERS_ITEM_TYPE_VALUES: set[
    AgentConfigToolsItemType0ParametersItemType
] = {
    "boolean",
    "number",
    "string",
}


def check_agent_config_tools_item_type_0_parameters_item_type(
    value: str,
) -> AgentConfigToolsItemType0ParametersItemType:
    if value in AGENT_CONFIG_TOOLS_ITEM_TYPE_0_PARAMETERS_ITEM_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AGENT_CONFIG_TOOLS_ITEM_TYPE_0_PARAMETERS_ITEM_TYPE_VALUES!r}"
    )
