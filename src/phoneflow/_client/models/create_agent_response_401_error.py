from typing import Literal

CreateAgentResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

CREATE_AGENT_RESPONSE_401_ERROR_VALUES: set[CreateAgentResponse401Error] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_create_agent_response_401_error(
    value: str,
) -> CreateAgentResponse401Error:
    if value in CREATE_AGENT_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_AGENT_RESPONSE_401_ERROR_VALUES!r}"
    )
