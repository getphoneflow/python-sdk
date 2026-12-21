from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import Literal, cast


T = TypeVar("T", bound="GetAgentVersionResponse404")


@_attrs_define
class GetAgentVersionResponse404:
    """
    Attributes:
        error (Literal['Agent version not found']):
    """

    error: Literal["Agent version not found"]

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
        error = cast(Literal["Agent version not found"], d.pop("error"))
        if error != "Agent version not found":
            raise ValueError(
                f"error must match const 'Agent version not found', got '{error}'"
            )

        get_agent_version_response_404 = cls(
            error=error,
        )

        return get_agent_version_response_404
