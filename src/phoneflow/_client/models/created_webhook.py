from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.created_webhook_events_item import (
    check_created_webhook_events_item,
)
from ..models.created_webhook_events_item import CreatedWebhookEventsItem
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
    from ..models.webhook_header_output import WebhookHeaderOutput


T = TypeVar("T", bound="CreatedWebhook")


@_attrs_define
class CreatedWebhook:
    """
    Attributes:
        id (UUID): Webhook ID Example: 3f6a1c9e-8b2d-4e7f-a5c3-1d9b0e4f7a62.
        name (str): Name of the webhook Example: Update CRM lead.
        url (str): HTTP(S) URL with a domain name that receives the events Example:
            https://example.com/webhooks/4f2a9c1e.
        events (list[CreatedWebhookEventsItem]): Events to receive: `call.started`, `call.ended` (also unanswered calls)
            or `call.extraction_completed` Example: ['call.extraction_completed'].
        agent_ids (list[UUID] | None): Agents whose events are sent. Null or empty for all agents Example:
            ['0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21'].
        headers (list[WebhookHeaderOutput]): Custom headers sent with every request Example: [{'key': 'Authorization',
            'value': 'Bearer 8f3c2a91d7'}].
        enabled (bool): Whether events are sent Example: True.
        created_at (datetime.datetime): When the webhook was created Example: 2026-12-07T10:00:00.000Z.
        updated_at (datetime.datetime): When the webhook was last updated Example: 2026-12-07T10:00:00.000Z.
        secret (str): Signing secret, returned only on creation Example:
            whsec_V8xwgJ4uiE19Dk5CKjg/Ijj2vlQ5B1uzDhPESDMuBvo=.
    """

    id: UUID
    name: str
    url: str
    events: list[CreatedWebhookEventsItem]
    agent_ids: list[UUID] | None
    headers: list[WebhookHeaderOutput]
    enabled: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime
    secret: str

    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_header_output import WebhookHeaderOutput  # noqa: PLC0415

        id = str(self.id)

        name = self.name

        url = self.url

        events = []
        for events_item_data in self.events:
            events_item: str = events_item_data
            events.append(events_item)

        agent_ids: list[str] | None
        if isinstance(self.agent_ids, list):
            agent_ids = []
            for agent_ids_type_0_item_data in self.agent_ids:
                agent_ids_type_0_item = str(agent_ids_type_0_item_data)
                agent_ids.append(agent_ids_type_0_item)

        else:
            agent_ids = self.agent_ids

        headers = []
        for headers_item_data in self.headers:
            headers_item = headers_item_data.to_dict()
            headers.append(headers_item)

        enabled = self.enabled

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        secret = self.secret

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "url": url,
                "events": events,
                "agentIds": agent_ids,
                "headers": headers,
                "enabled": enabled,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "secret": secret,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_header_output import WebhookHeaderOutput  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        url = d.pop("url")

        events = []
        _events = d.pop("events")
        for events_item_data in _events:
            events_item = check_created_webhook_events_item(events_item_data)

            events.append(events_item)

        def _parse_agent_ids(data: object) -> list[UUID] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                agent_ids_type_0 = []
                _agent_ids_type_0 = data
                for agent_ids_type_0_item_data in _agent_ids_type_0:
                    agent_ids_type_0_item = UUID(agent_ids_type_0_item_data)

                    agent_ids_type_0.append(agent_ids_type_0_item)

                return agent_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None, data)

        agent_ids = _parse_agent_ids(d.pop("agentIds"))

        headers = []
        _headers = d.pop("headers")
        for headers_item_data in _headers:
            headers_item = WebhookHeaderOutput.from_dict(headers_item_data)

            headers.append(headers_item)

        enabled = d.pop("enabled")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        secret = d.pop("secret")

        created_webhook = cls(
            id=id,
            name=name,
            url=url,
            events=events,
            agent_ids=agent_ids,
            headers=headers,
            enabled=enabled,
            created_at=created_at,
            updated_at=updated_at,
            secret=secret,
        )

        return created_webhook
