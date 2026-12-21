from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_webhook_body_events_item import (
    check_create_webhook_body_events_item,
)
from ..models.create_webhook_body_events_item import CreateWebhookBodyEventsItem
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
    from ..models.webhook_header import WebhookHeader


T = TypeVar("T", bound="CreateWebhookBody")


@_attrs_define
class CreateWebhookBody:
    """
    Attributes:
        name (str): Name of the webhook Example: Update CRM lead.
        url (str): HTTP(S) URL with a domain name that receives the events Example:
            https://example.com/webhooks/4f2a9c1e.
        events (list[CreateWebhookBodyEventsItem]): Events to receive: `call.started`, `call.ended` (also unanswered
            calls) or `call.extraction_completed` Example: ['call.extraction_completed'].
        agent_ids (list[UUID] | None | Unset): Agents whose events are sent. Null or empty for all agents Example:
            ['0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21'].
        headers (list[WebhookHeader] | Unset): Custom headers sent with every request Example: [{'key': 'Authorization',
            'value': 'Bearer 8f3c2a91d7'}].
    """

    name: str
    url: str
    events: list[CreateWebhookBodyEventsItem]
    agent_ids: list[UUID] | None | Unset = UNSET
    headers: list[WebhookHeader] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_header import WebhookHeader  # noqa: PLC0415

        name = self.name

        url = self.url

        events = []
        for events_item_data in self.events:
            events_item: str = events_item_data
            events.append(events_item)

        agent_ids: list[str] | None | Unset
        if isinstance(self.agent_ids, Unset):
            agent_ids = UNSET
        elif isinstance(self.agent_ids, list):
            agent_ids = []
            for agent_ids_type_0_item_data in self.agent_ids:
                agent_ids_type_0_item = str(agent_ids_type_0_item_data)
                agent_ids.append(agent_ids_type_0_item)

        else:
            agent_ids = self.agent_ids

        headers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.headers, Unset):
            headers = []
            for headers_item_data in self.headers:
                headers_item = headers_item_data.to_dict()
                headers.append(headers_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "url": url,
                "events": events,
            }
        )
        if agent_ids is not UNSET:
            field_dict["agentIds"] = agent_ids
        if headers is not UNSET:
            field_dict["headers"] = headers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_header import WebhookHeader  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        url = d.pop("url")

        events = []
        _events = d.pop("events")
        for events_item_data in _events:
            events_item = check_create_webhook_body_events_item(
                events_item_data
            )

            events.append(events_item)

        def _parse_agent_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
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
            return cast(list[UUID] | None | Unset, data)

        agent_ids = _parse_agent_ids(d.pop("agentIds", UNSET))

        _headers = d.pop("headers", UNSET)
        headers: list[WebhookHeader] | Unset = UNSET
        if _headers is not UNSET:
            headers = []
            for headers_item_data in _headers:
                headers_item = WebhookHeader.from_dict(headers_item_data)

                headers.append(headers_item)

        create_webhook_body = cls(
            name=name,
            url=url,
            events=events,
            agent_ids=agent_ids,
            headers=headers,
        )

        return create_webhook_body
