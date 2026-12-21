from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_call_extraction_body_model import (
    check_update_call_extraction_body_model,
)
from ..models.update_call_extraction_body_model import (
    UpdateCallExtractionBodyModel,
)
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
    from ..models.update_call_extraction_body_schema_type_0 import (
        UpdateCallExtractionBodySchemaType0,
    )
    from ..models.update_call_extraction_body_schema_type_1 import (
        UpdateCallExtractionBodySchemaType1,
    )
    from ..models.update_call_extraction_body_schema_type_2 import (
        UpdateCallExtractionBodySchemaType2,
    )


T = TypeVar("T", bound="UpdateCallExtractionBody")


@_attrs_define
class UpdateCallExtractionBody:
    """
    Attributes:
        name (str): Name of the extracted field Example: Booked.
        description (str): Instructions for the model on what to extract Example: Whether the caller booked a table
            during the call.
        schema (UpdateCallExtractionBodySchemaType0 | UpdateCallExtractionBodySchemaType1 |
            UpdateCallExtractionBodySchemaType2): Type of the value to extract
        agent_ids (list[UUID]): IDs of the agents whose completed calls run this extraction Example:
            ['0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21'].
        model (UpdateCallExtractionBodyModel | Unset): Model that reads the transcript Default: 'openai/gpt-5.4-mini'.
            Example: openai/gpt-5.4-mini.
    """

    name: str
    description: str
    schema: (
        UpdateCallExtractionBodySchemaType0
        | UpdateCallExtractionBodySchemaType1
        | UpdateCallExtractionBodySchemaType2
    )
    agent_ids: list[UUID]
    model: UpdateCallExtractionBodyModel | Unset = "openai/gpt-5.4-mini"

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_call_extraction_body_schema_type_0 import (
            UpdateCallExtractionBodySchemaType0,
        )  # noqa: PLC0415
        from ..models.update_call_extraction_body_schema_type_1 import (
            UpdateCallExtractionBodySchemaType1,
        )  # noqa: PLC0415
        from ..models.update_call_extraction_body_schema_type_2 import (
            UpdateCallExtractionBodySchemaType2,
        )  # noqa: PLC0415

        name = self.name

        description = self.description

        schema: dict[str, Any]
        if isinstance(self.schema, UpdateCallExtractionBodySchemaType0):
            schema = self.schema.to_dict()
        elif isinstance(self.schema, UpdateCallExtractionBodySchemaType1):
            schema = self.schema.to_dict()
        else:
            schema = self.schema.to_dict()

        agent_ids = []
        for agent_ids_item_data in self.agent_ids:
            agent_ids_item = str(agent_ids_item_data)
            agent_ids.append(agent_ids_item)

        model: str | Unset = UNSET
        if not isinstance(self.model, Unset):
            model = self.model

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "description": description,
                "schema": schema,
                "agentIds": agent_ids,
            }
        )
        if model is not UNSET:
            field_dict["model"] = model

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_call_extraction_body_schema_type_0 import (
            UpdateCallExtractionBodySchemaType0,
        )  # noqa: PLC0415
        from ..models.update_call_extraction_body_schema_type_1 import (
            UpdateCallExtractionBodySchemaType1,
        )  # noqa: PLC0415
        from ..models.update_call_extraction_body_schema_type_2 import (
            UpdateCallExtractionBodySchemaType2,
        )  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        description = d.pop("description")

        def _parse_schema(
            data: object,
        ) -> (
            UpdateCallExtractionBodySchemaType0
            | UpdateCallExtractionBodySchemaType1
            | UpdateCallExtractionBodySchemaType2
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                schema_type_0 = UpdateCallExtractionBodySchemaType0.from_dict(
                    data
                )

                return schema_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                schema_type_1 = UpdateCallExtractionBodySchemaType1.from_dict(
                    data
                )

                return schema_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            schema_type_2 = UpdateCallExtractionBodySchemaType2.from_dict(data)

            return schema_type_2

        schema = _parse_schema(d.pop("schema"))

        agent_ids = []
        _agent_ids = d.pop("agentIds")
        for agent_ids_item_data in _agent_ids:
            agent_ids_item = UUID(agent_ids_item_data)

            agent_ids.append(agent_ids_item)

        _model = d.pop("model", UNSET)
        model: UpdateCallExtractionBodyModel | Unset
        if isinstance(_model, Unset):
            model = UNSET
        else:
            model = check_update_call_extraction_body_model(_model)

        update_call_extraction_body = cls(
            name=name,
            description=description,
            schema=schema,
            agent_ids=agent_ids,
            model=model,
        )

        return update_call_extraction_body
