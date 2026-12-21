from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
    from ..models.create_batch_call_body_recipients_item import (
        CreateBatchCallBodyRecipientsItem,
    )


T = TypeVar("T", bound="CreateBatchCallBody")


@_attrs_define
class CreateBatchCallBody:
    """
    Attributes:
        name (str): Name of the batch call Example: December reminders.
        phone_number_id (UUID): ID of the phone number the calls are placed from Example:
            2d7f9b3c-6a1e-4c8d-9f2b-5e0a7c3d1b46.
        agent_id (UUID): ID of the agent that talks on the calls Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.
        recipients (list[CreateBatchCallBodyRecipientsItem]): People to call, up to 500
        agent_version_id (None | Unset | UUID): ID of the published agent version that runs. Null to run the agent's
            draft config. Example: 6c2a8e14-93b7-4d0f-a5e2-0c7f4b9d1e38.
        scheduled_at (datetime.datetime | None | Unset): When the calls are placed. Null to place them right away.
            Example: 2027-01-15T15:00:00.000Z.
    """

    name: str
    phone_number_id: UUID
    agent_id: UUID
    recipients: list[CreateBatchCallBodyRecipientsItem]
    agent_version_id: None | Unset | UUID = UNSET
    scheduled_at: datetime.datetime | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_batch_call_body_recipients_item import (
            CreateBatchCallBodyRecipientsItem,
        )  # noqa: PLC0415

        name = self.name

        phone_number_id = str(self.phone_number_id)

        agent_id = str(self.agent_id)

        recipients = []
        for recipients_item_data in self.recipients:
            recipients_item = recipients_item_data.to_dict()
            recipients.append(recipients_item)

        agent_version_id: None | str | Unset
        if isinstance(self.agent_version_id, Unset):
            agent_version_id = UNSET
        elif isinstance(self.agent_version_id, UUID):
            agent_version_id = str(self.agent_version_id)
        else:
            agent_version_id = self.agent_version_id

        scheduled_at: None | str | Unset
        if isinstance(self.scheduled_at, Unset):
            scheduled_at = UNSET
        elif isinstance(self.scheduled_at, datetime.datetime):
            scheduled_at = self.scheduled_at.isoformat()
        else:
            scheduled_at = self.scheduled_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "phoneNumberId": phone_number_id,
                "agentId": agent_id,
                "recipients": recipients,
            }
        )
        if agent_version_id is not UNSET:
            field_dict["agentVersionId"] = agent_version_id
        if scheduled_at is not UNSET:
            field_dict["scheduledAt"] = scheduled_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_batch_call_body_recipients_item import (
            CreateBatchCallBodyRecipientsItem,
        )  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        phone_number_id = UUID(d.pop("phoneNumberId"))

        agent_id = UUID(d.pop("agentId"))

        recipients = []
        _recipients = d.pop("recipients")
        for recipients_item_data in _recipients:
            recipients_item = CreateBatchCallBodyRecipientsItem.from_dict(
                recipients_item_data
            )

            recipients.append(recipients_item)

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

        def _parse_scheduled_at(
            data: object,
        ) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                scheduled_at_type_0 = datetime.datetime.fromisoformat(data)

                return scheduled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        scheduled_at = _parse_scheduled_at(d.pop("scheduledAt", UNSET))

        create_batch_call_body = cls(
            name=name,
            phone_number_id=phone_number_id,
            agent_id=agent_id,
            recipients=recipients,
            agent_version_id=agent_version_id,
            scheduled_at=scheduled_at,
        )

        return create_batch_call_body
