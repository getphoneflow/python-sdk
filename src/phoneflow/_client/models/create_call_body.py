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
    from ..models.create_call_body_metadata import CreateCallBodyMetadata
    from ..models.create_call_body_variables import CreateCallBodyVariables


T = TypeVar("T", bound="CreateCallBody")


@_attrs_define
class CreateCallBody:
    """
    Attributes:
        phone_number_id (UUID): ID of the organization's phone number to call from Example:
            2d7f9b3c-6a1e-4c8d-9f2b-5e0a7c3d1b46.
        to_number (str): Number to call, in E.164 Example: +14155550188.
        agent_id (UUID): ID of the agent that talks on the call Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.
        agent_version_id (None | Unset | UUID): ID of the published version to run. Defaults to the draft config.
            Example: 6c2a8e14-93b7-4d0f-a5e2-0c7f4b9d1e38.
        variables (CreateCallBodyVariables | Unset): Values for the agent's dynamic variables Example: {'first_name':
            'Ada'}.
        metadata (CreateCallBodyMetadata | Unset): Custom key-value pairs stored on the call and included in webhooks.
            Up to 50 keys, keys up to 40 characters, values up to 500 characters. Example: {'lead_id': 'crm_48213'}.
    """

    phone_number_id: UUID
    to_number: str
    agent_id: UUID
    agent_version_id: None | Unset | UUID = UNSET
    variables: CreateCallBodyVariables | Unset = UNSET
    metadata: CreateCallBodyMetadata | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_call_body_metadata import CreateCallBodyMetadata  # noqa: PLC0415
        from ..models.create_call_body_variables import CreateCallBodyVariables  # noqa: PLC0415

        phone_number_id = str(self.phone_number_id)

        to_number = self.to_number

        agent_id = str(self.agent_id)

        agent_version_id: None | str | Unset
        if isinstance(self.agent_version_id, Unset):
            agent_version_id = UNSET
        elif isinstance(self.agent_version_id, UUID):
            agent_version_id = str(self.agent_version_id)
        else:
            agent_version_id = self.agent_version_id

        variables: dict[str, Any] | Unset = UNSET
        if not isinstance(self.variables, Unset):
            variables = self.variables.to_dict()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "phoneNumberId": phone_number_id,
                "toNumber": to_number,
                "agentId": agent_id,
            }
        )
        if agent_version_id is not UNSET:
            field_dict["agentVersionId"] = agent_version_id
        if variables is not UNSET:
            field_dict["variables"] = variables
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_call_body_metadata import CreateCallBodyMetadata  # noqa: PLC0415
        from ..models.create_call_body_variables import CreateCallBodyVariables  # noqa: PLC0415

        d = dict(src_dict)
        phone_number_id = UUID(d.pop("phoneNumberId"))

        to_number = d.pop("toNumber")

        agent_id = UUID(d.pop("agentId"))

        def _parse_agent_version_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                agent_version_id_type_0 = UUID(data)

                return agent_version_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        agent_version_id = _parse_agent_version_id(
            d.pop("agentVersionId", UNSET)
        )

        _variables = d.pop("variables", UNSET)
        variables: CreateCallBodyVariables | Unset
        if isinstance(_variables, Unset):
            variables = UNSET
        else:
            variables = CreateCallBodyVariables.from_dict(_variables)

        _metadata = d.pop("metadata", UNSET)
        metadata: CreateCallBodyMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = CreateCallBodyMetadata.from_dict(_metadata)

        create_call_body = cls(
            phone_number_id=phone_number_id,
            to_number=to_number,
            agent_id=agent_id,
            agent_version_id=agent_version_id,
            variables=variables,
            metadata=metadata,
        )

        return create_call_body
