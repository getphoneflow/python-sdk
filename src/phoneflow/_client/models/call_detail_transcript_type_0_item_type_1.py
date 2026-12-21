from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from typing import Literal, cast

if TYPE_CHECKING:
    from ..models.call_detail_transcript_type_0_item_type_1_args import (
        CallDetailTranscriptType0ItemType1Args,
    )


T = TypeVar("T", bound="CallDetailTranscriptType0ItemType1")


@_attrs_define
class CallDetailTranscriptType0ItemType1:
    """
    Attributes:
        type_ (Literal['tool_call']):
        id (str):
        name (str): Name of the tool the agent called Example: book_table.
        args (CallDetailTranscriptType0ItemType1Args):  Example: {'party_size': 4}.
        created_at (int):
    """

    type_: Literal["tool_call"]
    id: str
    name: str
    args: CallDetailTranscriptType0ItemType1Args
    created_at: int

    def to_dict(self) -> dict[str, Any]:
        from ..models.call_detail_transcript_type_0_item_type_1_args import (
            CallDetailTranscriptType0ItemType1Args,
        )  # noqa: PLC0415

        type_ = self.type_

        id = self.id

        name = self.name

        args = self.args.to_dict()

        created_at = self.created_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "id": id,
                "name": name,
                "args": args,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.call_detail_transcript_type_0_item_type_1_args import (
            CallDetailTranscriptType0ItemType1Args,
        )  # noqa: PLC0415

        d = dict(src_dict)
        type_ = cast(Literal["tool_call"], d.pop("type"))
        if type_ != "tool_call":
            raise ValueError(
                f"type must match const 'tool_call', got '{type_}'"
            )

        id = d.pop("id")

        name = d.pop("name")

        args = CallDetailTranscriptType0ItemType1Args.from_dict(d.pop("args"))

        created_at = d.pop("createdAt")

        call_detail_transcript_type_0_item_type_1 = cls(
            type_=type_,
            id=id,
            name=name,
            args=args,
            created_at=created_at,
        )

        return call_detail_transcript_type_0_item_type_1
