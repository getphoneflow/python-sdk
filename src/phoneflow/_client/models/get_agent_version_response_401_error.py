from typing import Literal

GetAgentVersionResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

GET_AGENT_VERSION_RESPONSE_401_ERROR_VALUES: set[
    GetAgentVersionResponse401Error
] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_get_agent_version_response_401_error(
    value: str,
) -> GetAgentVersionResponse401Error:
    if value in GET_AGENT_VERSION_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_AGENT_VERSION_RESPONSE_401_ERROR_VALUES!r}"
    )
