from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
    from ..models.call import Call


T = TypeVar("T", bound="ListCallsResponse200")


@_attrs_define
class ListCallsResponse200:
    """
    Attributes:
        items (list[Call]):
        total (int): Calls matching the filters Example: 128.
        page (int):  Example: 1.
        page_size (int):  Example: 20.
    """

    items: list[Call]
    total: int
    page: int
    page_size: int

    def to_dict(self) -> dict[str, Any]:
        from ..models.call import Call  # noqa: PLC0415

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        total = self.total

        page = self.page

        page_size = self.page_size

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "items": items,
                "total": total,
                "page": page,
                "pageSize": page_size,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.call import Call  # noqa: PLC0415

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = Call.from_dict(items_item_data)

            items.append(items_item)

        total = d.pop("total")

        page = d.pop("page")

        page_size = d.pop("pageSize")

        list_calls_response_200 = cls(
            items=items,
            total=total,
            page=page,
            page_size=page_size,
        )

        return list_calls_response_200
