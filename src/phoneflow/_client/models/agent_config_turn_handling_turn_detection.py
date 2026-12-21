from typing import Literal

AgentConfigTurnHandlingTurnDetection = Literal["stt", "vad"]

AGENT_CONFIG_TURN_HANDLING_TURN_DETECTION_VALUES: set[
    AgentConfigTurnHandlingTurnDetection
] = {
    "stt",
    "vad",
}


def check_agent_config_turn_handling_turn_detection(
    value: str,
) -> AgentConfigTurnHandlingTurnDetection:
    if value in AGENT_CONFIG_TURN_HANDLING_TURN_DETECTION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AGENT_CONFIG_TURN_HANDLING_TURN_DETECTION_VALUES!r}"
    )
