from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import Literal, cast


T = TypeVar("T", bound="EndCallResponse409")


@_attrs_define
class EndCallResponse409:
    """
    Attributes:
        error (Literal['Call is not in progress']):
    """

    error: Literal["Call is not in progress"]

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
        error = cast(Literal["Call is not in progress"], d.pop("error"))
        if error != "Call is not in progress":
            raise ValueError(
                f"error must match const 'Call is not in progress', got '{error}'"
            )

        end_call_response_409 = cls(
            error=error,
        )

        return end_call_response_409
