from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.call_extraction_model import CallExtractionModel
from ..models.call_extraction_model import check_call_extraction_model
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
    from ..models.call_extraction_agents_item import CallExtractionAgentsItem
    from ..models.call_extraction_schema_type_0 import CallExtractionSchemaType0
    from ..models.call_extraction_schema_type_1 import CallExtractionSchemaType1
    from ..models.call_extraction_schema_type_2 import CallExtractionSchemaType2


T = TypeVar("T", bound="CallExtraction")


@_attrs_define
class CallExtraction:
    """
    Attributes:
        id (UUID): Call extraction ID Example: 5b1e9d3f-7a2c-4f8e-a6d0-9c3b7e1f5a28.
        name (str): Name of the extracted field Example: Booked.
        description (str): Instructions for the model on what to extract Example: Whether the caller booked a table
            during the call.
        model (CallExtractionModel): Model that reads the transcript Example: openai/gpt-5.4-mini.
        schema (CallExtractionSchemaType0 | CallExtractionSchemaType1 | CallExtractionSchemaType2): Type of the value to
            extract
        agents (list[CallExtractionAgentsItem]): Agents whose completed calls run this extraction
        created_at (datetime.datetime): When the call extraction was created Example: 2026-11-02T09:30:00.000Z.
        updated_at (datetime.datetime): When the call extraction was last updated Example: 2026-11-20T16:45:12.000Z.
    """

    id: UUID
    name: str
    description: str
    model: CallExtractionModel
    schema: (
        CallExtractionSchemaType0
        | CallExtractionSchemaType1
        | CallExtractionSchemaType2
    )
    agents: list[CallExtractionAgentsItem]
    created_at: datetime.datetime
    updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        from ..models.call_extraction_agents_item import (
            CallExtractionAgentsItem,
        )  # noqa: PLC0415
        from ..models.call_extraction_schema_type_0 import (
            CallExtractionSchemaType0,
        )  # noqa: PLC0415
        from ..models.call_extraction_schema_type_1 import (
            CallExtractionSchemaType1,
        )  # noqa: PLC0415
        from ..models.call_extraction_schema_type_2 import (
            CallExtractionSchemaType2,
        )  # noqa: PLC0415

        id = str(self.id)

        name = self.name

        description = self.description

        model: str = self.model

        schema: dict[str, Any]
        if isinstance(self.schema, CallExtractionSchemaType0):
            schema = self.schema.to_dict()
        elif isinstance(self.schema, CallExtractionSchemaType1):
            schema = self.schema.to_dict()
        else:
            schema = self.schema.to_dict()

        agents = []
        for agents_item_data in self.agents:
            agents_item = agents_item_data.to_dict()
            agents.append(agents_item)

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "description": description,
                "model": model,
                "schema": schema,
                "agents": agents,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.call_extraction_agents_item import (
            CallExtractionAgentsItem,
        )  # noqa: PLC0415
        from ..models.call_extraction_schema_type_0 import (
            CallExtractionSchemaType0,
        )  # noqa: PLC0415
        from ..models.call_extraction_schema_type_1 import (
            CallExtractionSchemaType1,
        )  # noqa: PLC0415
        from ..models.call_extraction_schema_type_2 import (
            CallExtractionSchemaType2,
        )  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        description = d.pop("description")

        model = check_call_extraction_model(d.pop("model"))

        def _parse_schema(
            data: object,
        ) -> (
            CallExtractionSchemaType0
            | CallExtractionSchemaType1
            | CallExtractionSchemaType2
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                schema_type_0 = CallExtractionSchemaType0.from_dict(data)

                return schema_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                schema_type_1 = CallExtractionSchemaType1.from_dict(data)

                return schema_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            schema_type_2 = CallExtractionSchemaType2.from_dict(data)

            return schema_type_2

        schema = _parse_schema(d.pop("schema"))

        agents = []
        _agents = d.pop("agents")
        for agents_item_data in _agents:
            agents_item = CallExtractionAgentsItem.from_dict(agents_item_data)

            agents.append(agents_item)

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        call_extraction = cls(
            id=id,
            name=name,
            description=description,
            model=model,
            schema=schema,
            agents=agents,
            created_at=created_at,
            updated_at=updated_at,
        )

        return call_extraction
