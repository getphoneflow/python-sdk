from typing import Literal

ListAgentsResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

LIST_AGENTS_RESPONSE_401_ERROR_VALUES: set[ListAgentsResponse401Error] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_list_agents_response_401_error(
    value: str,
) -> ListAgentsResponse401Error:
    if value in LIST_AGENTS_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_AGENTS_RESPONSE_401_ERROR_VALUES!r}"
    )
