from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="MeResponse")


@_attrs_define
class MeResponse:
    """
    Attributes:
        organization_id (str): ID of the organization the API key belongs to Example: org_01J9Z2K4M8N6P7Q3R5S1T2V4W6.
        organization_name (str): Name of the organization Example: Acme Corp.
    """

    organization_id: str
    organization_name: str

    def to_dict(self) -> dict[str, Any]:
        organization_id = self.organization_id

        organization_name = self.organization_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "organizationId": organization_id,
                "organizationName": organization_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        organization_id = d.pop("organizationId")

        organization_name = d.pop("organizationName")

        me_response = cls(
            organization_id=organization_id,
            organization_name=organization_name,
        )

        return me_response
