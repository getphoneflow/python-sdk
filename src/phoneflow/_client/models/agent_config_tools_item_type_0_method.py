from typing import Literal

AgentConfigToolsItemType0Method = Literal[
    "DELETE", "GET", "PATCH", "POST", "PUT"
]

AGENT_CONFIG_TOOLS_ITEM_TYPE_0_METHOD_VALUES: set[
    AgentConfigToolsItemType0Method
] = {
    "DELETE",
    "GET",
    "PATCH",
    "POST",
    "PUT",
}


def check_agent_config_tools_item_type_0_method(
    value: str,
) -> AgentConfigToolsItemType0Method:
    if value in AGENT_CONFIG_TOOLS_ITEM_TYPE_0_METHOD_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AGENT_CONFIG_TOOLS_ITEM_TYPE_0_METHOD_VALUES!r}"
    )
