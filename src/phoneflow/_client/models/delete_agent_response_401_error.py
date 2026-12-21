from typing import Literal

DeleteAgentResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

DELETE_AGENT_RESPONSE_401_ERROR_VALUES: set[DeleteAgentResponse401Error] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_delete_agent_response_401_error(
    value: str,
) -> DeleteAgentResponse401Error:
    if value in DELETE_AGENT_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DELETE_AGENT_RESPONSE_401_ERROR_VALUES!r}"
    )
