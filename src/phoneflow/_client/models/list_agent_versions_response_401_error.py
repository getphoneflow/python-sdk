from typing import Literal

ListAgentVersionsResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

LIST_AGENT_VERSIONS_RESPONSE_401_ERROR_VALUES: set[
    ListAgentVersionsResponse401Error
] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_list_agent_versions_response_401_error(
    value: str,
) -> ListAgentVersionsResponse401Error:
    if value in LIST_AGENT_VERSIONS_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_AGENT_VERSIONS_RESPONSE_401_ERROR_VALUES!r}"
    )
