from typing import Literal

AgentConfigBackgroundAudioSound = Literal[
    "call-center", "coffe-shop", "office", "reception", "street"
]

AGENT_CONFIG_BACKGROUND_AUDIO_SOUND_VALUES: set[
    AgentConfigBackgroundAudioSound
] = {
    "call-center",
    "coffe-shop",
    "office",
    "reception",
    "street",
}


def check_agent_config_background_audio_sound(
    value: str,
) -> AgentConfigBackgroundAudioSound:
    if value in AGENT_CONFIG_BACKGROUND_AUDIO_SOUND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AGENT_CONFIG_BACKGROUND_AUDIO_SOUND_VALUES!r}"
    )
