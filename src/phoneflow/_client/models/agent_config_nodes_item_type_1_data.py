from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
    from ..models.agent_config_nodes_item_type_1_data_end_call import (
        AgentConfigNodesItemType1DataEndCall,
    )
    from ..models.agent_config_nodes_item_type_1_data_extract_variables import (
        AgentConfigNodesItemType1DataExtractVariables,
    )
    from ..models.agent_config_nodes_item_type_1_data_ivr_navigation import (
        AgentConfigNodesItemType1DataIvrNavigation,
    )
    from ..models.agent_config_nodes_item_type_1_data_skip_turn import (
        AgentConfigNodesItemType1DataSkipTurn,
    )
    from ..models.agent_config_nodes_item_type_1_data_transfer_call import (
        AgentConfigNodesItemType1DataTransferCall,
    )


T = TypeVar("T", bound="AgentConfigNodesItemType1Data")


@_attrs_define
class AgentConfigNodesItemType1Data:
    """
    Attributes:
        name (str):
        prompt (str):
        end_call (AgentConfigNodesItemType1DataEndCall | Unset):
        extract_variables (AgentConfigNodesItemType1DataExtractVariables | Unset):
        ivr_navigation (AgentConfigNodesItemType1DataIvrNavigation | Unset):
        skip_turn (AgentConfigNodesItemType1DataSkipTurn | Unset):
        transfer_call (AgentConfigNodesItemType1DataTransferCall | Unset):
        tool_ids (list[str] | Unset):
        document_ids (list[UUID] | Unset):
    """

    name: str
    prompt: str
    end_call: AgentConfigNodesItemType1DataEndCall | Unset = UNSET
    extract_variables: AgentConfigNodesItemType1DataExtractVariables | Unset = (
        UNSET
    )
    ivr_navigation: AgentConfigNodesItemType1DataIvrNavigation | Unset = UNSET
    skip_turn: AgentConfigNodesItemType1DataSkipTurn | Unset = UNSET
    transfer_call: AgentConfigNodesItemType1DataTransferCall | Unset = UNSET
    tool_ids: list[str] | Unset = UNSET
    document_ids: list[UUID] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_config_nodes_item_type_1_data_end_call import (
            AgentConfigNodesItemType1DataEndCall,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_1_data_extract_variables import (
            AgentConfigNodesItemType1DataExtractVariables,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_1_data_ivr_navigation import (
            AgentConfigNodesItemType1DataIvrNavigation,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_1_data_skip_turn import (
            AgentConfigNodesItemType1DataSkipTurn,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_1_data_transfer_call import (
            AgentConfigNodesItemType1DataTransferCall,
        )  # noqa: PLC0415

        name = self.name

        prompt = self.prompt

        end_call: dict[str, Any] | Unset = UNSET
        if not isinstance(self.end_call, Unset):
            end_call = self.end_call.to_dict()

        extract_variables: dict[str, Any] | Unset = UNSET
        if not isinstance(self.extract_variables, Unset):
            extract_variables = self.extract_variables.to_dict()

        ivr_navigation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ivr_navigation, Unset):
            ivr_navigation = self.ivr_navigation.to_dict()

        skip_turn: dict[str, Any] | Unset = UNSET
        if not isinstance(self.skip_turn, Unset):
            skip_turn = self.skip_turn.to_dict()

        transfer_call: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transfer_call, Unset):
            transfer_call = self.transfer_call.to_dict()

        tool_ids: list[str] | Unset = UNSET
        if not isinstance(self.tool_ids, Unset):
            tool_ids = self.tool_ids

        document_ids: list[str] | Unset = UNSET
        if not isinstance(self.document_ids, Unset):
            document_ids = []
            for document_ids_item_data in self.document_ids:
                document_ids_item = str(document_ids_item_data)
                document_ids.append(document_ids_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "prompt": prompt,
            }
        )
        if end_call is not UNSET:
            field_dict["endCall"] = end_call
        if extract_variables is not UNSET:
            field_dict["extractVariables"] = extract_variables
        if ivr_navigation is not UNSET:
            field_dict["ivrNavigation"] = ivr_navigation
        if skip_turn is not UNSET:
            field_dict["skipTurn"] = skip_turn
        if transfer_call is not UNSET:
            field_dict["transferCall"] = transfer_call
        if tool_ids is not UNSET:
            field_dict["toolIds"] = tool_ids
        if document_ids is not UNSET:
            field_dict["documentIds"] = document_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_config_nodes_item_type_1_data_end_call import (
            AgentConfigNodesItemType1DataEndCall,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_1_data_extract_variables import (
            AgentConfigNodesItemType1DataExtractVariables,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_1_data_ivr_navigation import (
            AgentConfigNodesItemType1DataIvrNavigation,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_1_data_skip_turn import (
            AgentConfigNodesItemType1DataSkipTurn,
        )  # noqa: PLC0415
        from ..models.agent_config_nodes_item_type_1_data_transfer_call import (
            AgentConfigNodesItemType1DataTransferCall,
        )  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        prompt = d.pop("prompt")

        _end_call = d.pop("endCall", UNSET)
        end_call: AgentConfigNodesItemType1DataEndCall | Unset
        if isinstance(_end_call, Unset):
            end_call = UNSET
        else:
            end_call = AgentConfigNodesItemType1DataEndCall.from_dict(_end_call)

        _extract_variables = d.pop("extractVariables", UNSET)
        extract_variables: AgentConfigNodesItemType1DataExtractVariables | Unset
        if isinstance(_extract_variables, Unset):
            extract_variables = UNSET
        else:
            extract_variables = (
                AgentConfigNodesItemType1DataExtractVariables.from_dict(
                    _extract_variables
                )
            )

        _ivr_navigation = d.pop("ivrNavigation", UNSET)
        ivr_navigation: AgentConfigNodesItemType1DataIvrNavigation | Unset
        if isinstance(_ivr_navigation, Unset):
            ivr_navigation = UNSET
        else:
            ivr_navigation = (
                AgentConfigNodesItemType1DataIvrNavigation.from_dict(
                    _ivr_navigation
                )
            )

        _skip_turn = d.pop("skipTurn", UNSET)
        skip_turn: AgentConfigNodesItemType1DataSkipTurn | Unset
        if isinstance(_skip_turn, Unset):
            skip_turn = UNSET
        else:
            skip_turn = AgentConfigNodesItemType1DataSkipTurn.from_dict(
                _skip_turn
            )

        _transfer_call = d.pop("transferCall", UNSET)
        transfer_call: AgentConfigNodesItemType1DataTransferCall | Unset
        if isinstance(_transfer_call, Unset):
            transfer_call = UNSET
        else:
            transfer_call = AgentConfigNodesItemType1DataTransferCall.from_dict(
                _transfer_call
            )

        tool_ids = cast(list[str], d.pop("toolIds", UNSET))

        _document_ids = d.pop("documentIds", UNSET)
        document_ids: list[UUID] | Unset = UNSET
        if _document_ids is not UNSET:
            document_ids = []
            for document_ids_item_data in _document_ids:
                document_ids_item = UUID(document_ids_item_data)

                document_ids.append(document_ids_item)

        agent_config_nodes_item_type_1_data = cls(
            name=name,
            prompt=prompt,
            end_call=end_call,
            extract_variables=extract_variables,
            ivr_navigation=ivr_navigation,
            skip_turn=skip_turn,
            transfer_call=transfer_call,
            tool_ids=tool_ids,
            document_ids=document_ids,
        )

        return agent_config_nodes_item_type_1_data
