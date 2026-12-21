from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="PhoneNumber")


@_attrs_define
class PhoneNumber:
    """
    Attributes:
        id (UUID): Phone number ID Example: 2d7f9b3c-6a1e-4c8d-9f2b-5e0a7c3d1b46.
        number (str): Phone number in E.164, unique across Phoneflow Example: +14155550123.
        sip_address (None | str): Address of your SIP trunk, used to place outbound calls. Null if the number only
            receives calls. Example: sip.telnyx.com.
        sip_username (str): Username of your SIP trunk. Example: phoneflow-trunk.
        agent_id (None | UUID): ID of the agent that answers inbound calls to this number. Null to stop answering.
            Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.
        agent_version_id (None | UUID): ID of a published version of `agentId` to answer with. Null to always answer
            with the agent's latest draft config. Example: 6c2a8e14-93b7-4d0f-a5e2-0c7f4b9d1e38.
        created_at (datetime.datetime): When the phone number was added Example: 2026-11-02T09:30:00.000Z.
        updated_at (datetime.datetime): When the phone number was last updated Example: 2026-11-20T16:45:12.000Z.
    """

    id: UUID
    number: str
    sip_address: None | str
    sip_username: str
    agent_id: None | UUID
    agent_version_id: None | UUID
    created_at: datetime.datetime
    updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        number = self.number

        sip_address: None | str
        sip_address = self.sip_address

        sip_username = self.sip_username

        agent_id: None | str
        if isinstance(self.agent_id, UUID):
            agent_id = str(self.agent_id)
        else:
            agent_id = self.agent_id

        agent_version_id: None | str
        if isinstance(self.agent_version_id, UUID):
            agent_version_id = str(self.agent_version_id)
        else:
            agent_version_id = self.agent_version_id

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "number": number,
                "sipAddress": sip_address,
                "sipUsername": sip_username,
                "agentId": agent_id,
                "agentVersionId": agent_version_id,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        number = d.pop("number")

        def _parse_sip_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sip_address = _parse_sip_address(d.pop("sipAddress"))

        sip_username = d.pop("sipUsername")

        def _parse_agent_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                agent_id_type_0 = UUID(data)

                return agent_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        agent_id = _parse_agent_id(d.pop("agentId"))

        def _parse_agent_version_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                agent_version_id_type_0 = UUID(data)

                return agent_version_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        agent_version_id = _parse_agent_version_id(d.pop("agentVersionId"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        phone_number = cls(
            id=id,
            number=number,
            sip_address=sip_address,
            sip_username=sip_username,
            agent_id=agent_id,
            agent_version_id=agent_version_id,
            created_at=created_at,
            updated_at=updated_at,
        )

        return phone_number
