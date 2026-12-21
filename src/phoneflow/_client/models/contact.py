from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="Contact")


@_attrs_define
class Contact:
    """
    Attributes:
        id (UUID): Contact ID Example: 4e8b2c6a-1f3d-4a9e-b7c5-8d0f6e2a4b19.
        phone_number (None | str): Phone number in E.164, unique in the organization Example: +14155550188.
        external_id (None | str): Your own ID for the contact, unique in the organization Example: crm_48213.
        first_name (None | str):  Example: Ada.
        last_name (None | str):  Example: Lovelace.
        call_count (int): Number of calls with the contact Example: 3.
        total_duration_ms (int): Total duration of the calls in milliseconds Example: 412000.
        first_call_at (datetime.datetime | None): When the first call started Example: 2026-10-14T11:02:00.000Z.
        latest_call_at (datetime.datetime | None): When the latest call started Example: 2026-11-20T16:45:12.000Z.
        created_at (datetime.datetime): When the contact was created Example: 2026-10-14T11:02:00.000Z.
        updated_at (datetime.datetime): When the contact was last updated Example: 2026-11-20T16:48:41.000Z.
    """

    id: UUID
    phone_number: None | str
    external_id: None | str
    first_name: None | str
    last_name: None | str
    call_count: int
    total_duration_ms: int
    first_call_at: datetime.datetime | None
    latest_call_at: datetime.datetime | None
    created_at: datetime.datetime
    updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        phone_number: None | str
        phone_number = self.phone_number

        external_id: None | str
        external_id = self.external_id

        first_name: None | str
        first_name = self.first_name

        last_name: None | str
        last_name = self.last_name

        call_count = self.call_count

        total_duration_ms = self.total_duration_ms

        first_call_at: None | str
        if isinstance(self.first_call_at, datetime.datetime):
            first_call_at = self.first_call_at.isoformat()
        else:
            first_call_at = self.first_call_at

        latest_call_at: None | str
        if isinstance(self.latest_call_at, datetime.datetime):
            latest_call_at = self.latest_call_at.isoformat()
        else:
            latest_call_at = self.latest_call_at

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "phoneNumber": phone_number,
                "externalId": external_id,
                "firstName": first_name,
                "lastName": last_name,
                "callCount": call_count,
                "totalDurationMs": total_duration_ms,
                "firstCallAt": first_call_at,
                "latestCallAt": latest_call_at,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        def _parse_phone_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        phone_number = _parse_phone_number(d.pop("phoneNumber"))

        def _parse_external_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_id = _parse_external_id(d.pop("externalId"))

        def _parse_first_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        first_name = _parse_first_name(d.pop("firstName"))

        def _parse_last_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_name = _parse_last_name(d.pop("lastName"))

        call_count = d.pop("callCount")

        total_duration_ms = d.pop("totalDurationMs")

        def _parse_first_call_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_call_at_type_0 = datetime.datetime.fromisoformat(data)

                return first_call_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        first_call_at = _parse_first_call_at(d.pop("firstCallAt"))

        def _parse_latest_call_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                latest_call_at_type_0 = datetime.datetime.fromisoformat(data)

                return latest_call_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        latest_call_at = _parse_latest_call_at(d.pop("latestCallAt"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        contact = cls(
            id=id,
            phone_number=phone_number,
            external_id=external_id,
            first_name=first_name,
            last_name=last_name,
            call_count=call_count,
            total_duration_ms=total_duration_ms,
            first_call_at=first_call_at,
            latest_call_at=latest_call_at,
            created_at=created_at,
            updated_at=updated_at,
        )

        return contact
