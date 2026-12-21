from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
    from ..models.create_batch_call_body_recipients_item_variables import (
        CreateBatchCallBodyRecipientsItemVariables,
    )


T = TypeVar("T", bound="CreateBatchCallBodyRecipientsItem")


@_attrs_define
class CreateBatchCallBodyRecipientsItem:
    """
    Attributes:
        to_number (str): Number to call, in E.164 Example: +14155550188.
        variables (CreateBatchCallBodyRecipientsItemVariables | Unset): Values for the agent's dynamic variables
            Example: {'first_name': 'Ada'}.
    """

    to_number: str
    variables: CreateBatchCallBodyRecipientsItemVariables | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_batch_call_body_recipients_item_variables import (
            CreateBatchCallBodyRecipientsItemVariables,
        )  # noqa: PLC0415

        to_number = self.to_number

        variables: dict[str, Any] | Unset = UNSET
        if not isinstance(self.variables, Unset):
            variables = self.variables.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "toNumber": to_number,
            }
        )
        if variables is not UNSET:
            field_dict["variables"] = variables

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_batch_call_body_recipients_item_variables import (
            CreateBatchCallBodyRecipientsItemVariables,
        )  # noqa: PLC0415

        d = dict(src_dict)
        to_number = d.pop("toNumber")

        _variables = d.pop("variables", UNSET)
        variables: CreateBatchCallBodyRecipientsItemVariables | Unset
        if isinstance(_variables, Unset):
            variables = UNSET
        else:
            variables = CreateBatchCallBodyRecipientsItemVariables.from_dict(
                _variables
            )

        create_batch_call_body_recipients_item = cls(
            to_number=to_number,
            variables=variables,
        )

        return create_batch_call_body_recipients_item
