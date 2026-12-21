from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import Literal, cast


T = TypeVar("T", bound="CallDetailTranscriptType0ItemType2")


@_attrs_define
class CallDetailTranscriptType0ItemType2:
    """
    Attributes:
        type_ (Literal['transition']):
        id (str):
        node_id (str):
        node_name (str): Flow node the conversation moved to Example: Confirm booking.
        created_at (int):
    """

    type_: Literal["transition"]
    id: str
    node_id: str
    node_name: str
    created_at: int

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        id = self.id

        node_id = self.node_id

        node_name = self.node_name

        created_at = self.created_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "id": id,
                "nodeId": node_id,
                "nodeName": node_name,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = cast(Literal["transition"], d.pop("type"))
        if type_ != "transition":
            raise ValueError(
                f"type must match const 'transition', got '{type_}'"
            )

        id = d.pop("id")

        node_id = d.pop("nodeId")

        node_name = d.pop("nodeName")

        created_at = d.pop("createdAt")

        call_detail_transcript_type_0_item_type_2 = cls(
            type_=type_,
            id=id,
            node_id=node_id,
            node_name=node_name,
            created_at=created_at,
        )

        return call_detail_transcript_type_0_item_type_2
