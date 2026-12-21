from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.call_detail_extraction_results_item_status import (
    CallDetailExtractionResultsItemStatus,
)
from ..models.call_detail_extraction_results_item_status import (
    check_call_detail_extraction_results_item_status,
)
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
    from ..models.call_detail_extraction_results_item_schema import (
        CallDetailExtractionResultsItemSchema,
    )


T = TypeVar("T", bound="CallDetailExtractionResultsItem")


@_attrs_define
class CallDetailExtractionResultsItem:
    """
    Attributes:
        id (UUID):
        run_id (UUID): Shared by the results of the same run. A rerun adds a new run.
        call_extraction_id (None | UUID): Call extraction ID. Null if the extraction was deleted.
        name (str):  Example: Booked.
        model (str):  Example: openai/gpt-5.4-mini.
        schema (CallDetailExtractionResultsItemSchema): Type of the extracted value Example: {'type': 'boolean'}.
        status (CallDetailExtractionResultsItemStatus):
        value (bool | float | None | str): Null until completed Example: True.
        cost (None | str): Cost in USD of this extraction, as a decimal string. Null until completed. Example: 0.006000.
        created_at (datetime.datetime): When the run started
    """

    id: UUID
    run_id: UUID
    call_extraction_id: None | UUID
    name: str
    model: str
    schema: CallDetailExtractionResultsItemSchema
    status: CallDetailExtractionResultsItemStatus
    value: bool | float | None | str
    cost: None | str
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        from ..models.call_detail_extraction_results_item_schema import (
            CallDetailExtractionResultsItemSchema,
        )  # noqa: PLC0415

        id = str(self.id)

        run_id = str(self.run_id)

        call_extraction_id: None | str
        if isinstance(self.call_extraction_id, UUID):
            call_extraction_id = str(self.call_extraction_id)
        else:
            call_extraction_id = self.call_extraction_id

        name = self.name

        model = self.model

        schema = self.schema.to_dict()

        status: str = self.status

        value: bool | float | None | str
        value = self.value

        cost: None | str
        cost = self.cost

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "runId": run_id,
                "callExtractionId": call_extraction_id,
                "name": name,
                "model": model,
                "schema": schema,
                "status": status,
                "value": value,
                "cost": cost,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.call_detail_extraction_results_item_schema import (
            CallDetailExtractionResultsItemSchema,
        )  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        run_id = UUID(d.pop("runId"))

        def _parse_call_extraction_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                call_extraction_id_type_0 = UUID(data)

                return call_extraction_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        call_extraction_id = _parse_call_extraction_id(
            d.pop("callExtractionId")
        )

        name = d.pop("name")

        model = d.pop("model")

        schema = CallDetailExtractionResultsItemSchema.from_dict(
            d.pop("schema")
        )

        status = check_call_detail_extraction_results_item_status(
            d.pop("status")
        )

        def _parse_value(data: object) -> bool | float | None | str:
            if data is None:
                return data
            return cast(bool | float | None | str, data)

        value = _parse_value(d.pop("value"))

        def _parse_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cost = _parse_cost(d.pop("cost"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        call_detail_extraction_results_item = cls(
            id=id,
            run_id=run_id,
            call_extraction_id=call_extraction_id,
            name=name,
            model=model,
            schema=schema,
            status=status,
            value=value,
            cost=cost,
            created_at=created_at,
        )

        return call_detail_extraction_results_item
