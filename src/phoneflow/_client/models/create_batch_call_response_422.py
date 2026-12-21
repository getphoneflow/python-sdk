from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_batch_call_response_422_error import (
    check_create_batch_call_response_422_error,
)
from ..models.create_batch_call_response_422_error import (
    CreateBatchCallResponse422Error,
)
from typing import cast


T = TypeVar("T", bound="CreateBatchCallResponse422")


@_attrs_define
class CreateBatchCallResponse422:
    """
    Attributes:
        error (CreateBatchCallResponse422Error):
    """

    error: CreateBatchCallResponse422Error

    def to_dict(self) -> dict[str, Any]:
        error: str = self.error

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
        error = check_create_batch_call_response_422_error(d.pop("error"))

        create_batch_call_response_422 = cls(
            error=error,
        )

        return create_batch_call_response_422
