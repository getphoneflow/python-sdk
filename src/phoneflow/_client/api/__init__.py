"""Phoneflow API clients, with one method per operation."""

import datetime
from types import TracebackType
from typing import Any
from uuid import UUID

import httpx2

from ..client import AuthenticatedClient
from ..models import *
from ..types import UNSET, File, Unset
from .auth import get_me
from .agents import (
    list_agents,
    create_agent,
    get_agent,
    delete_agent,
    update_agent,
    list_agent_versions,
    get_agent_version,
    publish_agent,
)
from .calls import (
    list_calls,
    create_call,
    get_call,
    end_call,
    get_call_recording,
)
from .batch_calls import list_batch_calls, create_batch_call, get_batch_call
from .call_extractions import (
    list_call_extractions,
    create_call_extraction,
    get_call_extraction,
    update_call_extraction,
    delete_call_extraction,
)
from .contacts import list_contacts, get_contact
from .knowledge_base import (
    list_knowledge_base_documents,
    create_knowledge_base_document,
    get_knowledge_base_document,
    delete_knowledge_base_document,
    download_knowledge_base_document,
)
from .phone_numbers import (
    list_phone_numbers,
    create_phone_number,
    get_phone_number,
    delete_phone_number,
    update_phone_number,
)
from .webhooks import list_webhooks, create_webhook, get_webhook, delete_webhook


class PhoneflowError(Exception):
    """An error response from the Phoneflow API."""

    def __init__(self, status: int, message: str) -> None:
        super().__init__(message)
        self.status = status
        self.message = message


def _parse(
    client: AuthenticatedClient, operation: Any, response: httpx2.Response
) -> Any:
    # Raise before the generated parser runs: it rejects error messages that
    # the spec does not list.
    if response.is_error:
        try:
            message = response.json()["error"]
        except (ValueError, KeyError, TypeError):
            message = response.reason_phrase
        raise PhoneflowError(response.status_code, message)
    return operation._parse_response(client=client, response=response)


class PhoneflowClient:
    def __init__(self, client: AuthenticatedClient) -> None:
        self._client = client

    def _request(self, operation: Any, **kwargs: Any) -> Any:
        request = operation._get_kwargs(**kwargs)
        response = self._client.get_httpx_client().request(**request)
        return _parse(self._client, operation, response)

    def close(self) -> None:
        self._client.get_httpx_client().close()

    def __enter__(self) -> "PhoneflowClient":
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        self.close()

    def get_me(self) -> MeResponse:
        """Get current API key info

        Returns the organization associated with the API key.
        """
        return self._request(get_me)

    def list_agents(self) -> list[ListAgentsResponse200Item]:
        """List agents

        Returns all agents in the organization sorted by last updated.
        """
        return self._request(list_agents)

    def create_agent(self, *, name: str, config: AgentConfig) -> Agent:
        """Create an agent

        Creates an agent with a draft config.
        """
        return self._request(
            create_agent, body=CreateAgentBody(name=name, config=config)
        )

    def get_agent(self, id: UUID) -> Agent:
        """Get an agent

        Returns the agent with its draft config.
        """
        return self._request(get_agent, id=id)

    def delete_agent(self, id: UUID) -> DeleteAgentResponse200:
        """Delete an agent

        Deletes the agent and its versions.
        """
        return self._request(delete_agent, id=id)

    def update_agent(
        self,
        id: UUID,
        *,
        name: str | Unset = UNSET,
        config: AgentConfig | Unset = UNSET,
    ) -> Agent:
        """Update an agent

        Updates the agent and its draft config.
        """
        return self._request(
            update_agent, id=id, body=UpdateAgentBody(name=name, config=config)
        )

    def list_agent_versions(
        self, id: UUID
    ) -> list[ListAgentVersionsResponse200Item]:
        """List an agent's versions

        Returns all versions of the agent sorted by version number.
        """
        return self._request(list_agent_versions, id=id)

    def get_agent_version(self, id: UUID, number: int) -> AgentVersion:
        """Get an agent version

        Returns the agent version with its config.
        """
        return self._request(get_agent_version, id=id, number=number)

    def publish_agent(
        self,
        id: UUID,
        *,
        name: str | Unset = UNSET,
        description: str | Unset = UNSET,
    ) -> AgentVersion:
        """Publish an agent

        Snapshots the draft config as a new version with the next version
        number.
        """
        return self._request(
            publish_agent,
            id=id,
            body=PublishAgentBody(name=name, description=description),
        )

    def list_calls(
        self,
        *,
        page: int | Unset = 1,
        page_size: int | Unset = 20,
        agent_id: UUID | Unset = UNSET,
        batch_call_id: UUID | Unset = UNSET,
        contact_id: UUID | Unset = UNSET,
        channel: ListCallsChannel | Unset = UNSET,
        direction: ListCallsDirection | Unset = UNSET,
        status: ListCallsStatus | Unset = UNSET,
        started_after: datetime.datetime | Unset = UNSET,
        started_before: datetime.datetime | Unset = UNSET,
        sort_by: ListCallsSortBy | Unset = "startedAt",
        sort_dir: ListCallsSortDir | Unset = "desc",
    ) -> ListCallsResponse200:
        """List calls

        Returns all calls in the organization matching the filters sorted by
        start time, without transcripts and extraction results.
        """
        return self._request(
            list_calls,
            page=page,
            page_size=page_size,
            agent_id=agent_id,
            batch_call_id=batch_call_id,
            contact_id=contact_id,
            channel=channel,
            direction=direction,
            status=status,
            started_after=started_after,
            started_before=started_before,
            sort_by=sort_by,
            sort_dir=sort_dir,
        )

    def create_call(
        self,
        *,
        phone_number_id: UUID,
        to_number: str,
        agent_id: UUID,
        agent_version_id: None | Unset | UUID = UNSET,
        variables: CreateCallBodyVariables | Unset = UNSET,
        metadata: CreateCallBodyMetadata | Unset = UNSET,
    ) -> CreateCallResponse:
        """Place an outbound call

        Places an outbound call from a phone number of the organization, talking
        with the agent when the callee answers.
        """
        return self._request(
            create_call,
            body=CreateCallBody(
                phone_number_id=phone_number_id,
                to_number=to_number,
                agent_id=agent_id,
                agent_version_id=agent_version_id,
                variables=variables,
                metadata=metadata,
            ),
        )

    def get_call(self, id: UUID) -> CallDetail:
        """Get a call

        Returns the call with its transcript and extraction results.
        """
        return self._request(get_call, id=id)

    def end_call(self, id: UUID) -> EndCallResponse200:
        """End a call

        Ends an in-progress call.
        """
        return self._request(end_call, id=id)

    def get_call_recording(self, id: UUID) -> File:
        """Download a call recording

        Returns the MP4 audio recording of the call.
        """
        return self._request(get_call_recording, id=id)

    def list_batch_calls(self) -> list[BatchCall]:
        """List batch calls

        Returns all batch calls in the organization sorted by last updated.
        """
        return self._request(list_batch_calls)

    def create_batch_call(
        self,
        *,
        name: str,
        phone_number_id: UUID,
        agent_id: UUID,
        recipients: list[CreateBatchCallBodyRecipientsItem],
        agent_version_id: None | Unset | UUID = UNSET,
        scheduled_at: datetime.datetime | None | Unset = UNSET,
    ) -> BatchCall:
        """Create a batch call

        Creates a batch call that calls every recipient right away or at
        `scheduledAt`.
        """
        return self._request(
            create_batch_call,
            body=CreateBatchCallBody(
                name=name,
                phone_number_id=phone_number_id,
                agent_id=agent_id,
                recipients=recipients,
                agent_version_id=agent_version_id,
                scheduled_at=scheduled_at,
            ),
        )

    def get_batch_call(self, id: UUID) -> BatchCall:
        """Get a batch call

        Returns the batch call.
        """
        return self._request(get_batch_call, id=id)

    def list_call_extractions(self) -> list[CallExtraction]:
        """List call extractions

        Returns all call extractions in the organization sorted by creation
        date.
        """
        return self._request(list_call_extractions)

    def create_call_extraction(
        self,
        *,
        name: str,
        description: str,
        schema: CreateCallExtractionBodySchemaType0
        | CreateCallExtractionBodySchemaType1
        | CreateCallExtractionBodySchemaType2,
        agent_ids: list[UUID],
        model: CreateCallExtractionBodyModel | Unset = "openai/gpt-5.4-mini",
    ) -> CallExtraction:
        """Create a call extraction

        Creates a call extraction that runs on the completed calls of the given
        agents.
        """
        return self._request(
            create_call_extraction,
            body=CreateCallExtractionBody(
                name=name,
                description=description,
                schema=schema,
                agent_ids=agent_ids,
                model=model,
            ),
        )

    def get_call_extraction(self, id: UUID) -> CallExtraction:
        """Get a call extraction

        Returns the call extraction.
        """
        return self._request(get_call_extraction, id=id)

    def update_call_extraction(
        self,
        id: UUID,
        *,
        name: str,
        description: str,
        schema: UpdateCallExtractionBodySchemaType0
        | UpdateCallExtractionBodySchemaType1
        | UpdateCallExtractionBodySchemaType2,
        agent_ids: list[UUID],
        model: UpdateCallExtractionBodyModel | Unset = "openai/gpt-5.4-mini",
    ) -> CallExtraction:
        """Replace a call extraction

        Replaces every field of the call extraction, including its agents.
        """
        return self._request(
            update_call_extraction,
            id=id,
            body=UpdateCallExtractionBody(
                name=name,
                description=description,
                schema=schema,
                agent_ids=agent_ids,
                model=model,
            ),
        )

    def delete_call_extraction(
        self, id: UUID
    ) -> DeleteCallExtractionResponse200:
        """Delete a call extraction

        Deletes the call extraction.
        """
        return self._request(delete_call_extraction, id=id)

    def list_contacts(
        self,
        *,
        page: int | Unset = 1,
        page_size: int | Unset = 20,
        phone_number: str | Unset = UNSET,
        external_id: str | Unset = UNSET,
        sort_by: ListContactsSortBy | Unset = "latestCallAt",
        sort_dir: ListContactsSortDir | Unset = "desc",
    ) -> ListContactsResponse200:
        """List contacts

        Returns all contacts in the organization matching the filters sorted by
        latest call.
        """
        return self._request(
            list_contacts,
            page=page,
            page_size=page_size,
            phone_number=phone_number,
            external_id=external_id,
            sort_by=sort_by,
            sort_dir=sort_dir,
        )

    def get_contact(self, id: UUID) -> Contact:
        """Get a contact

        Returns the contact.
        """
        return self._request(get_contact, id=id)

    def list_knowledge_base_documents(self) -> list[KnowledgeBaseDocument]:
        """List knowledge base documents

        Returns all knowledge base documents in the organization sorted by
        creation date.
        """
        return self._request(list_knowledge_base_documents)

    def create_knowledge_base_document(
        self, *, file: File
    ) -> KnowledgeBaseDocument:
        """Upload a knowledge base document

        Uploads a file as `multipart/form-data` and indexes it so agents can
        search it.
        """
        return self._request(
            create_knowledge_base_document,
            body=CreateKnowledgeBaseDocumentBody(file=file),
        )

    def get_knowledge_base_document(self, id: UUID) -> KnowledgeBaseDocument:
        """Get a knowledge base document

        Returns the knowledge base document.
        """
        return self._request(get_knowledge_base_document, id=id)

    def delete_knowledge_base_document(
        self, id: UUID
    ) -> DeleteKnowledgeBaseDocumentResponse200:
        """Delete a knowledge base document

        Deletes the document and removes it from the search index.
        """
        return self._request(delete_knowledge_base_document, id=id)

    def download_knowledge_base_document(self, id: UUID) -> File:
        """Download a knowledge base document

        Returns the uploaded file.
        """
        return self._request(download_knowledge_base_document, id=id)

    def list_phone_numbers(self) -> list[PhoneNumber]:
        """List phone numbers

        Returns all phone numbers in the organization sorted by creation date.
        """
        return self._request(list_phone_numbers)

    def create_phone_number(
        self,
        *,
        number: str,
        sip_username: str,
        sip_password: str,
        sip_address: None | str | Unset = UNSET,
        agent_id: None | Unset | UUID = UNSET,
        agent_version_id: None | Unset | UUID = UNSET,
    ) -> PhoneNumber:
        """Add a phone number

        Adds a phone number from your SIP provider. The agent in `agentId`
        answers its inbound calls.
        """
        return self._request(
            create_phone_number,
            body=CreatePhoneNumberBody(
                number=number,
                sip_username=sip_username,
                sip_password=sip_password,
                sip_address=sip_address,
                agent_id=agent_id,
                agent_version_id=agent_version_id,
            ),
        )

    def get_phone_number(self, id: UUID) -> PhoneNumber:
        """Get a phone number

        Returns the phone number.
        """
        return self._request(get_phone_number, id=id)

    def delete_phone_number(self, id: UUID) -> DeletePhoneNumberResponse200:
        """Delete a phone number

        Deletes the phone number and its SIP trunk.
        """
        return self._request(delete_phone_number, id=id)

    def update_phone_number(
        self,
        id: UUID,
        *,
        number: str | Unset = UNSET,
        sip_address: None | str | Unset = UNSET,
        sip_username: str | Unset = UNSET,
        sip_password: str | Unset = UNSET,
        agent_id: None | Unset | UUID = UNSET,
        agent_version_id: None | Unset | UUID = UNSET,
    ) -> PhoneNumber:
        """Update a phone number

        Updates the phone number. Set `agentId` to the agent that answers its
        inbound calls, or to null to stop answering.
        """
        return self._request(
            update_phone_number,
            id=id,
            body=UpdatePhoneNumberBody(
                number=number,
                sip_address=sip_address,
                sip_username=sip_username,
                sip_password=sip_password,
                agent_id=agent_id,
                agent_version_id=agent_version_id,
            ),
        )

    def list_webhooks(self) -> list[Webhook]:
        """List webhooks

        Returns all webhooks in the organization sorted by creation date.
        """
        return self._request(list_webhooks)

    def create_webhook(
        self,
        *,
        name: str,
        url: str,
        events: list[CreateWebhookBodyEventsItem],
        agent_ids: list[UUID] | None | Unset = UNSET,
        headers: list[WebhookHeader] | Unset = UNSET,
    ) -> CreatedWebhook:
        """Create a webhook

        Creates a webhook that receives call events.

        Each event is a POST request with the JSON body `{ id, type, createdAt,
        data }`, where `data` is the call as returned by `GET /v1/calls/{id}`.
        Requests are signed with [Standard
        Webhooks](https://www.standardwebhooks.com/) using the `secret`,
        returned only in this response.

        5xx, 408 and 429 responses, timeouts (10 seconds) and network errors are
        retried for about 15 minutes. Use `webhook-id` to ignore duplicates.
        """
        return self._request(
            create_webhook,
            body=CreateWebhookBody(
                name=name,
                url=url,
                events=events,
                agent_ids=agent_ids,
                headers=headers,
            ),
        )

    def get_webhook(self, id: UUID) -> Webhook:
        """Get a webhook

        Returns the webhook.
        """
        return self._request(get_webhook, id=id)

    def delete_webhook(self, id: UUID) -> DeleteWebhookResponse200:
        """Delete a webhook

        Deletes the webhook. Pending deliveries are not sent.
        """
        return self._request(delete_webhook, id=id)


class AsyncPhoneflowClient:
    def __init__(self, client: AuthenticatedClient) -> None:
        self._client = client

    async def _request(self, operation: Any, **kwargs: Any) -> Any:
        request = operation._get_kwargs(**kwargs)
        response = await self._client.get_async_httpx_client().request(
            **request
        )
        return _parse(self._client, operation, response)

    async def close(self) -> None:
        await self._client.get_async_httpx_client().aclose()

    async def __aenter__(self) -> "AsyncPhoneflowClient":
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        await self.close()

    async def get_me(self) -> MeResponse:
        """Get current API key info

        Returns the organization associated with the API key.
        """
        return await self._request(get_me)

    async def list_agents(self) -> list[ListAgentsResponse200Item]:
        """List agents

        Returns all agents in the organization sorted by last updated.
        """
        return await self._request(list_agents)

    async def create_agent(self, *, name: str, config: AgentConfig) -> Agent:
        """Create an agent

        Creates an agent with a draft config.
        """
        return await self._request(
            create_agent, body=CreateAgentBody(name=name, config=config)
        )

    async def get_agent(self, id: UUID) -> Agent:
        """Get an agent

        Returns the agent with its draft config.
        """
        return await self._request(get_agent, id=id)

    async def delete_agent(self, id: UUID) -> DeleteAgentResponse200:
        """Delete an agent

        Deletes the agent and its versions.
        """
        return await self._request(delete_agent, id=id)

    async def update_agent(
        self,
        id: UUID,
        *,
        name: str | Unset = UNSET,
        config: AgentConfig | Unset = UNSET,
    ) -> Agent:
        """Update an agent

        Updates the agent and its draft config.
        """
        return await self._request(
            update_agent, id=id, body=UpdateAgentBody(name=name, config=config)
        )

    async def list_agent_versions(
        self, id: UUID
    ) -> list[ListAgentVersionsResponse200Item]:
        """List an agent's versions

        Returns all versions of the agent sorted by version number.
        """
        return await self._request(list_agent_versions, id=id)

    async def get_agent_version(self, id: UUID, number: int) -> AgentVersion:
        """Get an agent version

        Returns the agent version with its config.
        """
        return await self._request(get_agent_version, id=id, number=number)

    async def publish_agent(
        self,
        id: UUID,
        *,
        name: str | Unset = UNSET,
        description: str | Unset = UNSET,
    ) -> AgentVersion:
        """Publish an agent

        Snapshots the draft config as a new version with the next version
        number.
        """
        return await self._request(
            publish_agent,
            id=id,
            body=PublishAgentBody(name=name, description=description),
        )

    async def list_calls(
        self,
        *,
        page: int | Unset = 1,
        page_size: int | Unset = 20,
        agent_id: UUID | Unset = UNSET,
        batch_call_id: UUID | Unset = UNSET,
        contact_id: UUID | Unset = UNSET,
        channel: ListCallsChannel | Unset = UNSET,
        direction: ListCallsDirection | Unset = UNSET,
        status: ListCallsStatus | Unset = UNSET,
        started_after: datetime.datetime | Unset = UNSET,
        started_before: datetime.datetime | Unset = UNSET,
        sort_by: ListCallsSortBy | Unset = "startedAt",
        sort_dir: ListCallsSortDir | Unset = "desc",
    ) -> ListCallsResponse200:
        """List calls

        Returns all calls in the organization matching the filters sorted by
        start time, without transcripts and extraction results.
        """
        return await self._request(
            list_calls,
            page=page,
            page_size=page_size,
            agent_id=agent_id,
            batch_call_id=batch_call_id,
            contact_id=contact_id,
            channel=channel,
            direction=direction,
            status=status,
            started_after=started_after,
            started_before=started_before,
            sort_by=sort_by,
            sort_dir=sort_dir,
        )

    async def create_call(
        self,
        *,
        phone_number_id: UUID,
        to_number: str,
        agent_id: UUID,
        agent_version_id: None | Unset | UUID = UNSET,
        variables: CreateCallBodyVariables | Unset = UNSET,
        metadata: CreateCallBodyMetadata | Unset = UNSET,
    ) -> CreateCallResponse:
        """Place an outbound call

        Places an outbound call from a phone number of the organization, talking
        with the agent when the callee answers.
        """
        return await self._request(
            create_call,
            body=CreateCallBody(
                phone_number_id=phone_number_id,
                to_number=to_number,
                agent_id=agent_id,
                agent_version_id=agent_version_id,
                variables=variables,
                metadata=metadata,
            ),
        )

    async def get_call(self, id: UUID) -> CallDetail:
        """Get a call

        Returns the call with its transcript and extraction results.
        """
        return await self._request(get_call, id=id)

    async def end_call(self, id: UUID) -> EndCallResponse200:
        """End a call

        Ends an in-progress call.
        """
        return await self._request(end_call, id=id)

    async def get_call_recording(self, id: UUID) -> File:
        """Download a call recording

        Returns the MP4 audio recording of the call.
        """
        return await self._request(get_call_recording, id=id)

    async def list_batch_calls(self) -> list[BatchCall]:
        """List batch calls

        Returns all batch calls in the organization sorted by last updated.
        """
        return await self._request(list_batch_calls)

    async def create_batch_call(
        self,
        *,
        name: str,
        phone_number_id: UUID,
        agent_id: UUID,
        recipients: list[CreateBatchCallBodyRecipientsItem],
        agent_version_id: None | Unset | UUID = UNSET,
        scheduled_at: datetime.datetime | None | Unset = UNSET,
    ) -> BatchCall:
        """Create a batch call

        Creates a batch call that calls every recipient right away or at
        `scheduledAt`.
        """
        return await self._request(
            create_batch_call,
            body=CreateBatchCallBody(
                name=name,
                phone_number_id=phone_number_id,
                agent_id=agent_id,
                recipients=recipients,
                agent_version_id=agent_version_id,
                scheduled_at=scheduled_at,
            ),
        )

    async def get_batch_call(self, id: UUID) -> BatchCall:
        """Get a batch call

        Returns the batch call.
        """
        return await self._request(get_batch_call, id=id)

    async def list_call_extractions(self) -> list[CallExtraction]:
        """List call extractions

        Returns all call extractions in the organization sorted by creation
        date.
        """
        return await self._request(list_call_extractions)

    async def create_call_extraction(
        self,
        *,
        name: str,
        description: str,
        schema: CreateCallExtractionBodySchemaType0
        | CreateCallExtractionBodySchemaType1
        | CreateCallExtractionBodySchemaType2,
        agent_ids: list[UUID],
        model: CreateCallExtractionBodyModel | Unset = "openai/gpt-5.4-mini",
    ) -> CallExtraction:
        """Create a call extraction

        Creates a call extraction that runs on the completed calls of the given
        agents.
        """
        return await self._request(
            create_call_extraction,
            body=CreateCallExtractionBody(
                name=name,
                description=description,
                schema=schema,
                agent_ids=agent_ids,
                model=model,
            ),
        )

    async def get_call_extraction(self, id: UUID) -> CallExtraction:
        """Get a call extraction

        Returns the call extraction.
        """
        return await self._request(get_call_extraction, id=id)

    async def update_call_extraction(
        self,
        id: UUID,
        *,
        name: str,
        description: str,
        schema: UpdateCallExtractionBodySchemaType0
        | UpdateCallExtractionBodySchemaType1
        | UpdateCallExtractionBodySchemaType2,
        agent_ids: list[UUID],
        model: UpdateCallExtractionBodyModel | Unset = "openai/gpt-5.4-mini",
    ) -> CallExtraction:
        """Replace a call extraction

        Replaces every field of the call extraction, including its agents.
        """
        return await self._request(
            update_call_extraction,
            id=id,
            body=UpdateCallExtractionBody(
                name=name,
                description=description,
                schema=schema,
                agent_ids=agent_ids,
                model=model,
            ),
        )

    async def delete_call_extraction(
        self, id: UUID
    ) -> DeleteCallExtractionResponse200:
        """Delete a call extraction

        Deletes the call extraction.
        """
        return await self._request(delete_call_extraction, id=id)

    async def list_contacts(
        self,
        *,
        page: int | Unset = 1,
        page_size: int | Unset = 20,
        phone_number: str | Unset = UNSET,
        external_id: str | Unset = UNSET,
        sort_by: ListContactsSortBy | Unset = "latestCallAt",
        sort_dir: ListContactsSortDir | Unset = "desc",
    ) -> ListContactsResponse200:
        """List contacts

        Returns all contacts in the organization matching the filters sorted by
        latest call.
        """
        return await self._request(
            list_contacts,
            page=page,
            page_size=page_size,
            phone_number=phone_number,
            external_id=external_id,
            sort_by=sort_by,
            sort_dir=sort_dir,
        )

    async def get_contact(self, id: UUID) -> Contact:
        """Get a contact

        Returns the contact.
        """
        return await self._request(get_contact, id=id)

    async def list_knowledge_base_documents(
        self,
    ) -> list[KnowledgeBaseDocument]:
        """List knowledge base documents

        Returns all knowledge base documents in the organization sorted by
        creation date.
        """
        return await self._request(list_knowledge_base_documents)

    async def create_knowledge_base_document(
        self, *, file: File
    ) -> KnowledgeBaseDocument:
        """Upload a knowledge base document

        Uploads a file as `multipart/form-data` and indexes it so agents can
        search it.
        """
        return await self._request(
            create_knowledge_base_document,
            body=CreateKnowledgeBaseDocumentBody(file=file),
        )

    async def get_knowledge_base_document(
        self, id: UUID
    ) -> KnowledgeBaseDocument:
        """Get a knowledge base document

        Returns the knowledge base document.
        """
        return await self._request(get_knowledge_base_document, id=id)

    async def delete_knowledge_base_document(
        self, id: UUID
    ) -> DeleteKnowledgeBaseDocumentResponse200:
        """Delete a knowledge base document

        Deletes the document and removes it from the search index.
        """
        return await self._request(delete_knowledge_base_document, id=id)

    async def download_knowledge_base_document(self, id: UUID) -> File:
        """Download a knowledge base document

        Returns the uploaded file.
        """
        return await self._request(download_knowledge_base_document, id=id)

    async def list_phone_numbers(self) -> list[PhoneNumber]:
        """List phone numbers

        Returns all phone numbers in the organization sorted by creation date.
        """
        return await self._request(list_phone_numbers)

    async def create_phone_number(
        self,
        *,
        number: str,
        sip_username: str,
        sip_password: str,
        sip_address: None | str | Unset = UNSET,
        agent_id: None | Unset | UUID = UNSET,
        agent_version_id: None | Unset | UUID = UNSET,
    ) -> PhoneNumber:
        """Add a phone number

        Adds a phone number from your SIP provider. The agent in `agentId`
        answers its inbound calls.
        """
        return await self._request(
            create_phone_number,
            body=CreatePhoneNumberBody(
                number=number,
                sip_username=sip_username,
                sip_password=sip_password,
                sip_address=sip_address,
                agent_id=agent_id,
                agent_version_id=agent_version_id,
            ),
        )

    async def get_phone_number(self, id: UUID) -> PhoneNumber:
        """Get a phone number

        Returns the phone number.
        """
        return await self._request(get_phone_number, id=id)

    async def delete_phone_number(
        self, id: UUID
    ) -> DeletePhoneNumberResponse200:
        """Delete a phone number

        Deletes the phone number and its SIP trunk.
        """
        return await self._request(delete_phone_number, id=id)

    async def update_phone_number(
        self,
        id: UUID,
        *,
        number: str | Unset = UNSET,
        sip_address: None | str | Unset = UNSET,
        sip_username: str | Unset = UNSET,
        sip_password: str | Unset = UNSET,
        agent_id: None | Unset | UUID = UNSET,
        agent_version_id: None | Unset | UUID = UNSET,
    ) -> PhoneNumber:
        """Update a phone number

        Updates the phone number. Set `agentId` to the agent that answers its
        inbound calls, or to null to stop answering.
        """
        return await self._request(
            update_phone_number,
            id=id,
            body=UpdatePhoneNumberBody(
                number=number,
                sip_address=sip_address,
                sip_username=sip_username,
                sip_password=sip_password,
                agent_id=agent_id,
                agent_version_id=agent_version_id,
            ),
        )

    async def list_webhooks(self) -> list[Webhook]:
        """List webhooks

        Returns all webhooks in the organization sorted by creation date.
        """
        return await self._request(list_webhooks)

    async def create_webhook(
        self,
        *,
        name: str,
        url: str,
        events: list[CreateWebhookBodyEventsItem],
        agent_ids: list[UUID] | None | Unset = UNSET,
        headers: list[WebhookHeader] | Unset = UNSET,
    ) -> CreatedWebhook:
        """Create a webhook

        Creates a webhook that receives call events.

        Each event is a POST request with the JSON body `{ id, type, createdAt,
        data }`, where `data` is the call as returned by `GET /v1/calls/{id}`.
        Requests are signed with [Standard
        Webhooks](https://www.standardwebhooks.com/) using the `secret`,
        returned only in this response.

        5xx, 408 and 429 responses, timeouts (10 seconds) and network errors are
        retried for about 15 minutes. Use `webhook-id` to ignore duplicates.
        """
        return await self._request(
            create_webhook,
            body=CreateWebhookBody(
                name=name,
                url=url,
                events=events,
                agent_ids=agent_ids,
                headers=headers,
            ),
        )

    async def get_webhook(self, id: UUID) -> Webhook:
        """Get a webhook

        Returns the webhook.
        """
        return await self._request(get_webhook, id=id)

    async def delete_webhook(self, id: UUID) -> DeleteWebhookResponse200:
        """Delete a webhook

        Deletes the webhook. Pending deliveries are not sent.
        """
        return await self._request(delete_webhook, id=id)
