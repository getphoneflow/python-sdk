from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from typing import Literal, cast


T = TypeVar("T", bound="CreateCallExtractionBodySchemaType1")


@_attrs_define
class CreateCallExtractionBodySchemaType1:
    """
    Attributes:
        type_ (Literal['string']):
        choices (list[str]): Allowed values. Empty for free text. Example: ['breakfast', 'lunch', 'dinner'].
    """

    type_: Literal["string"]
    choices: list[str]

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        choices = self.choices

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "choices": choices,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = cast(Literal["string"], d.pop("type"))
        if type_ != "string":
            raise ValueError(f"type must match const 'string', got '{type_}'")

        choices = cast(list[str], d.pop("choices"))

        create_call_extraction_body_schema_type_1 = cls(
            type_=type_,
            choices=choices,
        )

        return create_call_extraction_body_schema_type_1
