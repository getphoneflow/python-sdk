from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import Literal, cast


T = TypeVar("T", bound="UpdateCallExtractionBodySchemaType2")


@_attrs_define
class UpdateCallExtractionBodySchemaType2:
    """
    Attributes:
        type_ (Literal['number']):
        minimum (float | Unset):  Example: 1.
        maximum (float | Unset):  Example: 12.
    """

    type_: Literal["number"]
    minimum: float | Unset = UNSET
    maximum: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        minimum = self.minimum

        maximum = self.maximum

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
            }
        )
        if minimum is not UNSET:
            field_dict["minimum"] = minimum
        if maximum is not UNSET:
            field_dict["maximum"] = maximum

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = cast(Literal["number"], d.pop("type"))
        if type_ != "number":
            raise ValueError(f"type must match const 'number', got '{type_}'")

        minimum = d.pop("minimum", UNSET)

        maximum = d.pop("maximum", UNSET)

        update_call_extraction_body_schema_type_2 = cls(
            type_=type_,
            minimum=minimum,
            maximum=maximum,
        )

        return update_call_extraction_body_schema_type_2
