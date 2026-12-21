from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import Literal, cast


T = TypeVar("T", bound="CreateBatchCallResponse402")


@_attrs_define
class CreateBatchCallResponse402:
    """
    Attributes:
        error (Literal['Insufficient credits']):
    """

    error: Literal["Insufficient credits"]

    def to_dict(self) -> dict[str, Any]:
        error = self.error

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "error": error,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        error = cast(Literal["Insufficient credits"], d.pop("error"))
        if error != "Insufficient credits":
            raise ValueError(
                f"error must match const 'Insufficient credits', got '{error}'"
            )

        create_batch_call_response_402 = cls(
            error=error,
        )

        return create_batch_call_response_402
