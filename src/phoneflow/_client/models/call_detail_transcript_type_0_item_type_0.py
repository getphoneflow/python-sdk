from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.call_detail_transcript_type_0_item_type_0_role import (
    CallDetailTranscriptType0ItemType0Role,
)
from ..models.call_detail_transcript_type_0_item_type_0_role import (
    check_call_detail_transcript_type_0_item_type_0_role,
)
from typing import cast
from typing import Literal, cast


T = TypeVar("T", bound="CallDetailTranscriptType0ItemType0")


@_attrs_define
class CallDetailTranscriptType0ItemType0:
    """
    Attributes:
        type_ (Literal['message']):
        id (str):
        role (CallDetailTranscriptType0ItemType0Role): `user` is the person on the call
        content (str):  Example: Hi, I'd like to book a table.
        created_at (int): Milliseconds since the call started Example: 1520.
    """

    type_: Literal["message"]
    id: str
    role: CallDetailTranscriptType0ItemType0Role
    content: str
    created_at: int

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        id = self.id

        role: str = self.role

        content = self.content

        created_at = self.created_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "id": id,
                "role": role,
                "content": content,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = cast(Literal["message"], d.pop("type"))
        if type_ != "message":
            raise ValueError(f"type must match const 'message', got '{type_}'")

        id = d.pop("id")

        role = check_call_detail_transcript_type_0_item_type_0_role(
            d.pop("role")
        )

        content = d.pop("content")

        created_at = d.pop("createdAt")

        call_detail_transcript_type_0_item_type_0 = cls(
            type_=type_,
            id=id,
            role=role,
            content=content,
            created_at=created_at,
        )

        return call_detail_transcript_type_0_item_type_0
