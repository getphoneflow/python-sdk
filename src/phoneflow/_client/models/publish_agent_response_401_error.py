from typing import Literal

PublishAgentResponse401Error = Literal[
    "API key has expired", "Invalid API key", "Missing API key"
]

PUBLISH_AGENT_RESPONSE_401_ERROR_VALUES: set[PublishAgentResponse401Error] = {
    "API key has expired",
    "Invalid API key",
    "Missing API key",
}


def check_publish_agent_response_401_error(
    value: str,
) -> PublishAgentResponse401Error:
    if value in PUBLISH_AGENT_RESPONSE_401_ERROR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PUBLISH_AGENT_RESPONSE_401_ERROR_VALUES!r}"
    )
