from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID


T = TypeVar("T", bound="CreatePhoneNumberBody")


@_attrs_define
class CreatePhoneNumberBody:
    """
    Attributes:
        number (str): Phone number in E.164, unique across Phoneflow Example: +14155550123.
        sip_username (str): Username of your SIP trunk. Example: phoneflow-trunk.
        sip_password (str): Password of your SIP trunk. Write-only: it is never returned. Example: s3cret-trunk-
            password.
        sip_address (None | str | Unset): Address of your SIP trunk, used to place outbound calls. Null if the number
            only receives calls. Example: sip.telnyx.com.
        agent_id (None | Unset | UUID): ID of the agent that answers inbound calls to this number. Null to stop
            answering. Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.
        agent_version_id (None | Unset | UUID): ID of a published version of `agentId` to answer with. Null to always
            answer with the agent's latest draft config. Example: 6c2a8e14-93b7-4d0f-a5e2-0c7f4b9d1e38.
    """

    number: str
    sip_username: str
    sip_password: str
    sip_address: None | str | Unset = UNSET
    agent_id: None | Unset | UUID = UNSET
    agent_version_id: None | Unset | UUID = UNSET

    def to_dict(self) -> dict[str, Any]:
        number = self.number

        sip_username = self.sip_username

        sip_password = self.sip_password

        sip_address: None | str | Unset
        if isinstance(self.sip_address, Unset):
            sip_address = UNSET
        else:
            sip_address = self.sip_address

        agent_id: None | str | Unset
        if isinstance(self.agent_id, Unset):
            agent_id = UNSET
        elif isinstance(self.agent_id, UUID):
            agent_id = str(self.agent_id)
        else:
            agent_id = self.agent_id

        agent_version_id: None | str | Unset
        if isinstance(self.agent_version_id, Unset):
            agent_version_id = UNSET
        elif isinstance(self.agent_version_id, UUID):
            agent_version_id = str(self.agent_version_id)
        else:
            agent_version_id = self.agent_version_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "number": number,
                "sipUsername": sip_username,
                "sipPassword": sip_password,
            }
        )
        if sip_address is not UNSET:
            field_dict["sipAddress"] = sip_address
        if agent_id is not UNSET:
            field_dict["agentId"] = agent_id
        if agent_version_id is not UNSET:
            field_dict["agentVersionId"] = agent_version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        number = d.pop("number")

        sip_username = d.pop("sipUsername")

        sip_password = d.pop("sipPassword")

        def _parse_sip_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sip_address = _parse_sip_address(d.pop("sipAddress", UNSET))

        def _parse_agent_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                agent_id_type_0 = UUID(data)

                return agent_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        agent_id = _parse_agent_id(d.pop("agentId", UNSET))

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

        create_phone_number_body = cls(
            number=number,
            sip_username=sip_username,
            sip_password=sip_password,
            sip_address=sip_address,
            agent_id=agent_id,
            agent_version_id=agent_version_id,
        )

        return create_phone_number_body
