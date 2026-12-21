from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.agent_config_tools_item_type_0_method import (
    AgentConfigToolsItemType0Method,
)
from ..models.agent_config_tools_item_type_0_method import (
    check_agent_config_tools_item_type_0_method,
)
from typing import cast
from typing import Literal, cast

if TYPE_CHECKING:
    from ..models.agent_config_tools_item_type_0_headers_item import (
        AgentConfigToolsItemType0HeadersItem,
    )
    from ..models.agent_config_tools_item_type_0_parameters_item import (
        AgentConfigToolsItemType0ParametersItem,
    )
    from ..models.agent_config_tools_item_type_0_query_parameters_item import (
        AgentConfigToolsItemType0QueryParametersItem,
    )
    from ..models.agent_config_tools_item_type_0_response_variables_item import (
        AgentConfigToolsItemType0ResponseVariablesItem,
    )


T = TypeVar("T", bound="AgentConfigToolsItemType0")


@_attrs_define
class AgentConfigToolsItemType0:
    """
    Attributes:
        id (str):
        type_ (Literal['webhook']):
        name (str):
        description (str):
        parameters (list[AgentConfigToolsItemType0ParametersItem]):
        method (AgentConfigToolsItemType0Method):
        url (str):
        timeout_ms (int):
        max_retries (int):
        headers (list[AgentConfigToolsItemType0HeadersItem]):
        query_parameters (list[AgentConfigToolsItemType0QueryParametersItem]):
        body (str):
        response_variables (list[AgentConfigToolsItemType0ResponseVariablesItem]):
    """

    id: str
    type_: Literal["webhook"]
    name: str
    description: str
    parameters: list[AgentConfigToolsItemType0ParametersItem]
    method: AgentConfigToolsItemType0Method
    url: str
    timeout_ms: int
    max_retries: int
    headers: list[AgentConfigToolsItemType0HeadersItem]
    query_parameters: list[AgentConfigToolsItemType0QueryParametersItem]
    body: str
    response_variables: list[AgentConfigToolsItemType0ResponseVariablesItem]

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_config_tools_item_type_0_headers_item import (
            AgentConfigToolsItemType0HeadersItem,
        )  # noqa: PLC0415
        from ..models.agent_config_tools_item_type_0_parameters_item import (
            AgentConfigToolsItemType0ParametersItem,
        )  # noqa: PLC0415
        from ..models.agent_config_tools_item_type_0_query_parameters_item import (
            AgentConfigToolsItemType0QueryParametersItem,
        )  # noqa: PLC0415
        from ..models.agent_config_tools_item_type_0_response_variables_item import (
            AgentConfigToolsItemType0ResponseVariablesItem,
        )  # noqa: PLC0415

        id = self.id

        type_ = self.type_

        name = self.name

        description = self.description

        parameters = []
        for parameters_item_data in self.parameters:
            parameters_item = parameters_item_data.to_dict()
            parameters.append(parameters_item)

        method: str = self.method

        url = self.url

        timeout_ms = self.timeout_ms

        max_retries = self.max_retries

        headers = []
        for headers_item_data in self.headers:
            headers_item = headers_item_data.to_dict()
            headers.append(headers_item)

        query_parameters = []
        for query_parameters_item_data in self.query_parameters:
            query_parameters_item = query_parameters_item_data.to_dict()
            query_parameters.append(query_parameters_item)

        body = self.body

        response_variables = []
        for response_variables_item_data in self.response_variables:
            response_variables_item = response_variables_item_data.to_dict()
            response_variables.append(response_variables_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "type": type_,
                "name": name,
                "description": description,
                "parameters": parameters,
                "method": method,
                "url": url,
                "timeoutMs": timeout_ms,
                "maxRetries": max_retries,
                "headers": headers,
                "queryParameters": query_parameters,
                "body": body,
                "responseVariables": response_variables,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_config_tools_item_type_0_headers_item import (
            AgentConfigToolsItemType0HeadersItem,
        )  # noqa: PLC0415
        from ..models.agent_config_tools_item_type_0_parameters_item import (
            AgentConfigToolsItemType0ParametersItem,
        )  # noqa: PLC0415
        from ..models.agent_config_tools_item_type_0_query_parameters_item import (
            AgentConfigToolsItemType0QueryParametersItem,
        )  # noqa: PLC0415
        from ..models.agent_config_tools_item_type_0_response_variables_item import (
            AgentConfigToolsItemType0ResponseVariablesItem,
        )  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        type_ = cast(Literal["webhook"], d.pop("type"))
        if type_ != "webhook":
            raise ValueError(f"type must match const 'webhook', got '{type_}'")

        name = d.pop("name")

        description = d.pop("description")

        parameters = []
        _parameters = d.pop("parameters")
        for parameters_item_data in _parameters:
            parameters_item = AgentConfigToolsItemType0ParametersItem.from_dict(
                parameters_item_data
            )

            parameters.append(parameters_item)

        method = check_agent_config_tools_item_type_0_method(d.pop("method"))

        url = d.pop("url")

        timeout_ms = d.pop("timeoutMs")

        max_retries = d.pop("maxRetries")

        headers = []
        _headers = d.pop("headers")
        for headers_item_data in _headers:
            headers_item = AgentConfigToolsItemType0HeadersItem.from_dict(
                headers_item_data
            )

            headers.append(headers_item)

        query_parameters = []
        _query_parameters = d.pop("queryParameters")
        for query_parameters_item_data in _query_parameters:
            query_parameters_item = (
                AgentConfigToolsItemType0QueryParametersItem.from_dict(
                    query_parameters_item_data
                )
            )

            query_parameters.append(query_parameters_item)

        body = d.pop("body")

        response_variables = []
        _response_variables = d.pop("responseVariables")
        for response_variables_item_data in _response_variables:
            response_variables_item = (
                AgentConfigToolsItemType0ResponseVariablesItem.from_dict(
                    response_variables_item_data
                )
            )

            response_variables.append(response_variables_item)

        agent_config_tools_item_type_0 = cls(
            id=id,
            type_=type_,
            name=name,
            description=description,
            parameters=parameters,
            method=method,
            url=url,
            timeout_ms=timeout_ms,
            max_retries=max_retries,
            headers=headers,
            query_parameters=query_parameters,
            body=body,
            response_variables=response_variables,
        )

        return agent_config_tools_item_type_0
