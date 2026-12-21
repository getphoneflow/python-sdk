from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.list_call_extractions_response_401_error import (
    check_list_call_extractions_response_401_error,
)
from ..models.list_call_extractions_response_401_error import (
    ListCallExtractionsResponse401Error,
)
from typing import cast


T = TypeVar("T", bound="ListCallExtractionsResponse401")


@_attrs_define
class ListCallExtractionsResponse401:
    """
    Attributes:
        error (ListCallExtractionsResponse401Error):
    """

    error: ListCallExtractionsResponse401Error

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
        error = check_list_call_extractions_response_401_error(d.pop("error"))

        list_call_extractions_response_401 = cls(
            error=error,
        )

        return list_call_extractions_response_401
