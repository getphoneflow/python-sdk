from typing import Literal

AgentConfigEdgesItemDataConditionType1ConditionsItemOperator = Literal[
    "contains",
    "equals",
    "exists",
    "greater_or_equal",
    "greater_than",
    "less_or_equal",
    "less_than",
    "not_contains",
    "not_equals",
    "not_exists",
]

AGENT_CONFIG_EDGES_ITEM_DATA_CONDITION_TYPE_1_CONDITIONS_ITEM_OPERATOR_VALUES: set[
    AgentConfigEdgesItemDataConditionType1ConditionsItemOperator
] = {
    "contains",
    "equals",
    "exists",
    "greater_or_equal",
    "greater_than",
    "less_or_equal",
    "less_than",
    "not_contains",
    "not_equals",
    "not_exists",
}


def check_agent_config_edges_item_data_condition_type_1_conditions_item_operator(
    value: str,
) -> AgentConfigEdgesItemDataConditionType1ConditionsItemOperator:
    if (
        value
        in AGENT_CONFIG_EDGES_ITEM_DATA_CONDITION_TYPE_1_CONDITIONS_ITEM_OPERATOR_VALUES
    ):
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AGENT_CONFIG_EDGES_ITEM_DATA_CONDITION_TYPE_1_CONDITIONS_ITEM_OPERATOR_VALUES!r}"
    )
