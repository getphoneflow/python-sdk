from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.agent_config_turn_handling_turn_detection import (
    AgentConfigTurnHandlingTurnDetection,
)
from ..models.agent_config_turn_handling_turn_detection import (
    check_agent_config_turn_handling_turn_detection,
)
from typing import cast

if TYPE_CHECKING:
    from ..models.agent_config_turn_handling_endpointing_type_0 import (
        AgentConfigTurnHandlingEndpointingType0,
    )
    from ..models.agent_config_turn_handling_endpointing_type_1 import (
        AgentConfigTurnHandlingEndpointingType1,
    )
    from ..models.agent_config_turn_handling_interruption_type_0 import (
        AgentConfigTurnHandlingInterruptionType0,
    )
    from ..models.agent_config_turn_handling_interruption_type_1 import (
        AgentConfigTurnHandlingInterruptionType1,
    )
    from ..models.agent_config_turn_handling_preemptive_generation_type_0 import (
        AgentConfigTurnHandlingPreemptiveGenerationType0,
    )
    from ..models.agent_config_turn_handling_preemptive_generation_type_1 import (
        AgentConfigTurnHandlingPreemptiveGenerationType1,
    )


T = TypeVar("T", bound="AgentConfigTurnHandling")


@_attrs_define
class AgentConfigTurnHandling:
    """
    Attributes:
        turn_detection (AgentConfigTurnHandlingTurnDetection):
        endpointing (AgentConfigTurnHandlingEndpointingType0 | AgentConfigTurnHandlingEndpointingType1):
        preemptive_generation (AgentConfigTurnHandlingPreemptiveGenerationType0 |
            AgentConfigTurnHandlingPreemptiveGenerationType1):
        interruption (AgentConfigTurnHandlingInterruptionType0 | AgentConfigTurnHandlingInterruptionType1):
    """

    turn_detection: AgentConfigTurnHandlingTurnDetection
    endpointing: (
        AgentConfigTurnHandlingEndpointingType0
        | AgentConfigTurnHandlingEndpointingType1
    )
    preemptive_generation: (
        AgentConfigTurnHandlingPreemptiveGenerationType0
        | AgentConfigTurnHandlingPreemptiveGenerationType1
    )
    interruption: (
        AgentConfigTurnHandlingInterruptionType0
        | AgentConfigTurnHandlingInterruptionType1
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_config_turn_handling_endpointing_type_0 import (
            AgentConfigTurnHandlingEndpointingType0,
        )  # noqa: PLC0415
        from ..models.agent_config_turn_handling_endpointing_type_1 import (
            AgentConfigTurnHandlingEndpointingType1,
        )  # noqa: PLC0415
        from ..models.agent_config_turn_handling_interruption_type_0 import (
            AgentConfigTurnHandlingInterruptionType0,
        )  # noqa: PLC0415
        from ..models.agent_config_turn_handling_interruption_type_1 import (
            AgentConfigTurnHandlingInterruptionType1,
        )  # noqa: PLC0415
        from ..models.agent_config_turn_handling_preemptive_generation_type_0 import (
            AgentConfigTurnHandlingPreemptiveGenerationType0,
        )  # noqa: PLC0415
        from ..models.agent_config_turn_handling_preemptive_generation_type_1 import (
            AgentConfigTurnHandlingPreemptiveGenerationType1,
        )  # noqa: PLC0415

        turn_detection: str = self.turn_detection

        endpointing: dict[str, Any]
        if isinstance(
            self.endpointing, AgentConfigTurnHandlingEndpointingType0
        ):
            endpointing = self.endpointing.to_dict()
        else:
            endpointing = self.endpointing.to_dict()

        preemptive_generation: dict[str, Any]
        if isinstance(
            self.preemptive_generation,
            AgentConfigTurnHandlingPreemptiveGenerationType0,
        ):
            preemptive_generation = self.preemptive_generation.to_dict()
        else:
            preemptive_generation = self.preemptive_generation.to_dict()

        interruption: dict[str, Any]
        if isinstance(
            self.interruption, AgentConfigTurnHandlingInterruptionType0
        ):
            interruption = self.interruption.to_dict()
        else:
            interruption = self.interruption.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "turnDetection": turn_detection,
                "endpointing": endpointing,
                "preemptiveGeneration": preemptive_generation,
                "interruption": interruption,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_config_turn_handling_endpointing_type_0 import (
            AgentConfigTurnHandlingEndpointingType0,
        )  # noqa: PLC0415
        from ..models.agent_config_turn_handling_endpointing_type_1 import (
            AgentConfigTurnHandlingEndpointingType1,
        )  # noqa: PLC0415
        from ..models.agent_config_turn_handling_interruption_type_0 import (
            AgentConfigTurnHandlingInterruptionType0,
        )  # noqa: PLC0415
        from ..models.agent_config_turn_handling_interruption_type_1 import (
            AgentConfigTurnHandlingInterruptionType1,
        )  # noqa: PLC0415
        from ..models.agent_config_turn_handling_preemptive_generation_type_0 import (
            AgentConfigTurnHandlingPreemptiveGenerationType0,
        )  # noqa: PLC0415
        from ..models.agent_config_turn_handling_preemptive_generation_type_1 import (
            AgentConfigTurnHandlingPreemptiveGenerationType1,
        )  # noqa: PLC0415

        d = dict(src_dict)
        turn_detection = check_agent_config_turn_handling_turn_detection(
            d.pop("turnDetection")
        )

        def _parse_endpointing(
            data: object,
        ) -> (
            AgentConfigTurnHandlingEndpointingType0
            | AgentConfigTurnHandlingEndpointingType1
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                endpointing_type_0 = (
                    AgentConfigTurnHandlingEndpointingType0.from_dict(data)
                )

                return endpointing_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            endpointing_type_1 = (
                AgentConfigTurnHandlingEndpointingType1.from_dict(data)
            )

            return endpointing_type_1

        endpointing = _parse_endpointing(d.pop("endpointing"))

        def _parse_preemptive_generation(
            data: object,
        ) -> (
            AgentConfigTurnHandlingPreemptiveGenerationType0
            | AgentConfigTurnHandlingPreemptiveGenerationType1
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                preemptive_generation_type_0 = (
                    AgentConfigTurnHandlingPreemptiveGenerationType0.from_dict(
                        data
                    )
                )

                return preemptive_generation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            preemptive_generation_type_1 = (
                AgentConfigTurnHandlingPreemptiveGenerationType1.from_dict(data)
            )

            return preemptive_generation_type_1

        preemptive_generation = _parse_preemptive_generation(
            d.pop("preemptiveGeneration")
        )

        def _parse_interruption(
            data: object,
        ) -> (
            AgentConfigTurnHandlingInterruptionType0
            | AgentConfigTurnHandlingInterruptionType1
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                interruption_type_0 = (
                    AgentConfigTurnHandlingInterruptionType0.from_dict(data)
                )

                return interruption_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            interruption_type_1 = (
                AgentConfigTurnHandlingInterruptionType1.from_dict(data)
            )

            return interruption_type_1

        interruption = _parse_interruption(d.pop("interruption"))

        agent_config_turn_handling = cls(
            turn_detection=turn_detection,
            endpointing=endpointing,
            preemptive_generation=preemptive_generation,
            interruption=interruption,
        )

        return agent_config_turn_handling
