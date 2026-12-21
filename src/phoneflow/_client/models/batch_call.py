from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.batch_call_status import BatchCallStatus
from ..models.batch_call_status import check_batch_call_status
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="BatchCall")


@_attrs_define
class BatchCall:
    """
    Attributes:
        id (UUID): Batch call ID Example: 8e4c2a6f-1b3d-4f9a-b5e7-0d2c8a4f6b13.
        name (str): Name of the batch call Example: December reminders.
        phone_number_id (UUID): ID of the phone number the calls are placed from Example:
            2d7f9b3c-6a1e-4c8d-9f2b-5e0a7c3d1b46.
        agent_id (UUID): ID of the agent that talks on the calls Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.
        agent_version_id (None | UUID): ID of the published agent version that runs. Null to run the agent's draft
            config. Example: 6c2a8e14-93b7-4d0f-a5e2-0c7f4b9d1e38.
        status (BatchCallStatus): `triggered` once the calls started being placed Example: triggered.
        scheduled_at (datetime.datetime | None): When the calls are placed. Null to place them right away. Example:
            2027-01-15T15:00:00.000Z.
        total_count (int): Number of recipients Example: 250.
        created_at (datetime.datetime): When the batch call was created Example: 2026-11-28T10:12:00.000Z.
        updated_at (datetime.datetime): When the batch call was last updated Example: 2026-12-01T15:00:02.000Z.
    """

    id: UUID
    name: str
    phone_number_id: UUID
    agent_id: UUID
    agent_version_id: None | UUID
    status: BatchCallStatus
    scheduled_at: datetime.datetime | None
    total_count: int
    created_at: datetime.datetime
    updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        phone_number_id = str(self.phone_number_id)

        agent_id = str(self.agent_id)

        agent_version_id: None | str
        if isinstance(self.agent_version_id, UUID):
            agent_version_id = str(self.agent_version_id)
        else:
            agent_version_id = self.agent_version_id

        status: str = self.status

        scheduled_at: None | str
        if isinstance(self.scheduled_at, datetime.datetime):
            scheduled_at = self.scheduled_at.isoformat()
        else:
            scheduled_at = self.scheduled_at

        total_count = self.total_count

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "phoneNumberId": phone_number_id,
                "agentId": agent_id,
                "agentVersionId": agent_version_id,
                "status": status,
                "scheduledAt": scheduled_at,
                "totalCount": total_count,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        phone_number_id = UUID(d.pop("phoneNumberId"))

        agent_id = UUID(d.pop("agentId"))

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

        status = check_batch_call_status(d.pop("status"))

        def _parse_scheduled_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                scheduled_at_type_0 = datetime.datetime.fromisoformat(data)

                return scheduled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        scheduled_at = _parse_scheduled_at(d.pop("scheduledAt"))

        total_count = d.pop("totalCount")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        batch_call = cls(
            id=id,
            name=name,
            phone_number_id=phone_number_id,
            agent_id=agent_id,
            agent_version_id=agent_version_id,
            status=status,
            scheduled_at=scheduled_at,
            total_count=total_count,
            created_at=created_at,
            updated_at=updated_at,
        )

        return batch_call
