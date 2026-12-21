from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.call_detail_channel import CallDetailChannel
from ..models.call_detail_channel import check_call_detail_channel
from ..models.call_detail_direction import CallDetailDirection
from ..models.call_detail_direction import check_call_detail_direction
from ..models.call_detail_end_reason_type_0 import CallDetailEndReasonType0
from ..models.call_detail_end_reason_type_0 import (
    check_call_detail_end_reason_type_0,
)
from ..models.call_detail_status import CallDetailStatus
from ..models.call_detail_status import check_call_detail_status
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
    from ..models.call_detail_extraction_results_item import (
        CallDetailExtractionResultsItem,
    )
    from ..models.call_detail_metadata_type_0 import CallDetailMetadataType0
    from ..models.call_detail_transcript_type_0_item_type_0 import (
        CallDetailTranscriptType0ItemType0,
    )
    from ..models.call_detail_transcript_type_0_item_type_1 import (
        CallDetailTranscriptType0ItemType1,
    )
    from ..models.call_detail_transcript_type_0_item_type_2 import (
        CallDetailTranscriptType0ItemType2,
    )
    from ..models.call_detail_variables_type_0 import CallDetailVariablesType0


T = TypeVar("T", bound="CallDetail")


@_attrs_define
class CallDetail:
    """
    Attributes:
        id (UUID): Call ID Example: 9a1c5e7b-2d4f-4b8a-8e6c-3f0d2a7b9c14.
        agent_id (UUID): ID of the agent that handled the call Example: 0b9d4f3e-5c1a-4f7e-9a63-2f8f1d6c7b21.
        agent_version_id (None | UUID): ID of the published agent version that ran. Null when the call ran the draft
            config. Example: 6c2a8e14-93b7-4d0f-a5e2-0c7f4b9d1e38.
        batch_call_id (None | UUID): ID of the batch call that placed it, if any
        contact_id (None | UUID): ID of the contact matched by the caller's phone number Example:
            4e8b2c6a-1f3d-4a9e-b7c5-8d0f6e2a4b19.
        channel (CallDetailChannel): `phone_call` over the phone network, `web_call` from a browser test Example:
            phone_call.
        direction (CallDetailDirection): Whether the agent received or placed the call Example: outbound.
        status (CallDetailStatus): `no_answer` when an outbound call was not picked up Example: completed.
        end_reason (CallDetailEndReasonType0 | None): Why the call ended. Null while in progress. Example: user_hangup.
        from_number (None | str): Caller number in E.164. Null for web calls. Example: +14155550123.
        to_number (None | str): Callee number in E.164. Null for web calls. Example: +14155550188.
        started_at (datetime.datetime): When the call started Example: 2026-11-20T16:45:12.000Z.
        ended_at (datetime.datetime | None): When the call ended. Null while in progress. Example:
            2026-11-20T16:48:40.000Z.
        duration_ms (int | None): Duration in milliseconds. Null while in progress. Example: 208000.
        stt_model (str): Speech-to-text model Example: deepgram/nova-3.
        llm_model (str): Language model Example: openai/gpt-5.4-mini.
        tts_model (str): Text-to-speech model Example: cartesia/sonic-3.
        stt_cost (None | str): Speech-to-text cost in USD, as a decimal string. Null until the call ends. Example:
            0.014200.
        llm_cost (None | str): Language model cost in USD, as a decimal string. Null until the call ends. Example:
            0.006100.
        tts_cost (None | str): Text-to-speech cost in USD, as a decimal string. Null until the call ends. Example:
            0.020800.
        telephony_cost (None | str): Telephony cost in USD, as a decimal string. Null until the call ends. Example:
            0.010400.
        platform_cost (None | str): Platform fee in USD, as a decimal string. Null until the call ends. Example:
            0.034700.
        extraction_cost (None | str): Call extractions cost in USD, as a decimal string. Grows as extractions complete.
            Null until the call ends. Example: 0.006900.
        total_cost (None | str): Total cost in USD, as a decimal string. Null until the call ends. Example: 0.093100.
        variables (CallDetailVariablesType0 | None): Values of the agent's dynamic variables for this call Example:
            {'first_name': 'Ada'}.
        metadata (CallDetailMetadataType0 | None): Custom key-value pairs attached when the call was placed Example:
            {'lead_id': 'crm_48213'}.
        created_at (datetime.datetime): When the call record was created Example: 2026-11-20T16:45:12.000Z.
        updated_at (datetime.datetime): When the call record was last updated Example: 2026-11-20T16:48:41.000Z.
        transcript (list[CallDetailTranscriptType0ItemType0 | CallDetailTranscriptType0ItemType1 |
            CallDetailTranscriptType0ItemType2] | None): Messages, tool calls and flow transitions in order. Null until the
            call ends.
        extraction_results (list[CallDetailExtractionResultsItem]): Results of the agent's call extractions over the
            transcript, latest run first.
    """

    id: UUID
    agent_id: UUID
    agent_version_id: None | UUID
    batch_call_id: None | UUID
    contact_id: None | UUID
    channel: CallDetailChannel
    direction: CallDetailDirection
    status: CallDetailStatus
    end_reason: CallDetailEndReasonType0 | None
    from_number: None | str
    to_number: None | str
    started_at: datetime.datetime
    ended_at: datetime.datetime | None
    duration_ms: int | None
    stt_model: str
    llm_model: str
    tts_model: str
    stt_cost: None | str
    llm_cost: None | str
    tts_cost: None | str
    telephony_cost: None | str
    platform_cost: None | str
    extraction_cost: None | str
    total_cost: None | str
    variables: CallDetailVariablesType0 | None
    metadata: CallDetailMetadataType0 | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
    transcript: (
        list[
            CallDetailTranscriptType0ItemType0
            | CallDetailTranscriptType0ItemType1
            | CallDetailTranscriptType0ItemType2
        ]
        | None
    )
    extraction_results: list[CallDetailExtractionResultsItem]

    def to_dict(self) -> dict[str, Any]:
        from ..models.call_detail_extraction_results_item import (
            CallDetailExtractionResultsItem,
        )  # noqa: PLC0415
        from ..models.call_detail_metadata_type_0 import CallDetailMetadataType0  # noqa: PLC0415
        from ..models.call_detail_transcript_type_0_item_type_0 import (
            CallDetailTranscriptType0ItemType0,
        )  # noqa: PLC0415
        from ..models.call_detail_transcript_type_0_item_type_1 import (
            CallDetailTranscriptType0ItemType1,
        )  # noqa: PLC0415
        from ..models.call_detail_transcript_type_0_item_type_2 import (
            CallDetailTranscriptType0ItemType2,
        )  # noqa: PLC0415
        from ..models.call_detail_variables_type_0 import (
            CallDetailVariablesType0,
        )  # noqa: PLC0415

        id = str(self.id)

        agent_id = str(self.agent_id)

        agent_version_id: None | str
        if isinstance(self.agent_version_id, UUID):
            agent_version_id = str(self.agent_version_id)
        else:
            agent_version_id = self.agent_version_id

        batch_call_id: None | str
        if isinstance(self.batch_call_id, UUID):
            batch_call_id = str(self.batch_call_id)
        else:
            batch_call_id = self.batch_call_id

        contact_id: None | str
        if isinstance(self.contact_id, UUID):
            contact_id = str(self.contact_id)
        else:
            contact_id = self.contact_id

        channel: str = self.channel

        direction: str = self.direction

        status: str = self.status

        end_reason: None | str
        if isinstance(self.end_reason, str):
            end_reason = self.end_reason
        else:
            end_reason = self.end_reason

        from_number: None | str
        from_number = self.from_number

        to_number: None | str
        to_number = self.to_number

        started_at = self.started_at.isoformat()

        ended_at: None | str
        if isinstance(self.ended_at, datetime.datetime):
            ended_at = self.ended_at.isoformat()
        else:
            ended_at = self.ended_at

        duration_ms: int | None
        duration_ms = self.duration_ms

        stt_model = self.stt_model

        llm_model = self.llm_model

        tts_model = self.tts_model

        stt_cost: None | str
        stt_cost = self.stt_cost

        llm_cost: None | str
        llm_cost = self.llm_cost

        tts_cost: None | str
        tts_cost = self.tts_cost

        telephony_cost: None | str
        telephony_cost = self.telephony_cost

        platform_cost: None | str
        platform_cost = self.platform_cost

        extraction_cost: None | str
        extraction_cost = self.extraction_cost

        total_cost: None | str
        total_cost = self.total_cost

        variables: dict[str, Any] | None
        if isinstance(self.variables, CallDetailVariablesType0):
            variables = self.variables.to_dict()
        else:
            variables = self.variables

        metadata: dict[str, Any] | None
        if isinstance(self.metadata, CallDetailMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        transcript: list[dict[str, Any]] | None
        if isinstance(self.transcript, list):
            transcript = []
            for transcript_type_0_item_data in self.transcript:
                transcript_type_0_item: dict[str, Any]
                if isinstance(
                    transcript_type_0_item_data,
                    CallDetailTranscriptType0ItemType0,
                ):
                    transcript_type_0_item = (
                        transcript_type_0_item_data.to_dict()
                    )
                elif isinstance(
                    transcript_type_0_item_data,
                    CallDetailTranscriptType0ItemType1,
                ):
                    transcript_type_0_item = (
                        transcript_type_0_item_data.to_dict()
                    )
                else:
                    transcript_type_0_item = (
                        transcript_type_0_item_data.to_dict()
                    )

                transcript.append(transcript_type_0_item)

        else:
            transcript = self.transcript

        extraction_results = []
        for extraction_results_item_data in self.extraction_results:
            extraction_results_item = extraction_results_item_data.to_dict()
            extraction_results.append(extraction_results_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "agentId": agent_id,
                "agentVersionId": agent_version_id,
                "batchCallId": batch_call_id,
                "contactId": contact_id,
                "channel": channel,
                "direction": direction,
                "status": status,
                "endReason": end_reason,
                "fromNumber": from_number,
                "toNumber": to_number,
                "startedAt": started_at,
                "endedAt": ended_at,
                "durationMs": duration_ms,
                "sttModel": stt_model,
                "llmModel": llm_model,
                "ttsModel": tts_model,
                "sttCost": stt_cost,
                "llmCost": llm_cost,
                "ttsCost": tts_cost,
                "telephonyCost": telephony_cost,
                "platformCost": platform_cost,
                "extractionCost": extraction_cost,
                "totalCost": total_cost,
                "variables": variables,
                "metadata": metadata,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "transcript": transcript,
                "extractionResults": extraction_results,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.call_detail_extraction_results_item import (
            CallDetailExtractionResultsItem,
        )  # noqa: PLC0415
        from ..models.call_detail_metadata_type_0 import CallDetailMetadataType0  # noqa: PLC0415
        from ..models.call_detail_transcript_type_0_item_type_0 import (
            CallDetailTranscriptType0ItemType0,
        )  # noqa: PLC0415
        from ..models.call_detail_transcript_type_0_item_type_1 import (
            CallDetailTranscriptType0ItemType1,
        )  # noqa: PLC0415
        from ..models.call_detail_transcript_type_0_item_type_2 import (
            CallDetailTranscriptType0ItemType2,
        )  # noqa: PLC0415
        from ..models.call_detail_variables_type_0 import (
            CallDetailVariablesType0,
        )  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        agent_id = UUID(d.pop("agentId"))

        def _parse_agent_version_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                agent_version_id_type_0 = UUID(data)

                return agent_version_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        agent_version_id = _parse_agent_version_id(d.pop("agentVersionId"))

        def _parse_batch_call_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                batch_call_id_type_0 = UUID(data)

                return batch_call_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        batch_call_id = _parse_batch_call_id(d.pop("batchCallId"))

        def _parse_contact_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contact_id_type_0 = UUID(data)

                return contact_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        contact_id = _parse_contact_id(d.pop("contactId"))

        channel = check_call_detail_channel(d.pop("channel"))

        direction = check_call_detail_direction(d.pop("direction"))

        status = check_call_detail_status(d.pop("status"))

        def _parse_end_reason(data: object) -> CallDetailEndReasonType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_reason_type_0 = check_call_detail_end_reason_type_0(data)

                return end_reason_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CallDetailEndReasonType0 | None, data)

        end_reason = _parse_end_reason(d.pop("endReason"))

        def _parse_from_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        from_number = _parse_from_number(d.pop("fromNumber"))

        def _parse_to_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        to_number = _parse_to_number(d.pop("toNumber"))

        started_at = datetime.datetime.fromisoformat(d.pop("startedAt"))

        def _parse_ended_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ended_at_type_0 = datetime.datetime.fromisoformat(data)

                return ended_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        ended_at = _parse_ended_at(d.pop("endedAt"))

        def _parse_duration_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        duration_ms = _parse_duration_ms(d.pop("durationMs"))

        stt_model = d.pop("sttModel")

        llm_model = d.pop("llmModel")

        tts_model = d.pop("ttsModel")

        def _parse_stt_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        stt_cost = _parse_stt_cost(d.pop("sttCost"))

        def _parse_llm_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        llm_cost = _parse_llm_cost(d.pop("llmCost"))

        def _parse_tts_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tts_cost = _parse_tts_cost(d.pop("ttsCost"))

        def _parse_telephony_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        telephony_cost = _parse_telephony_cost(d.pop("telephonyCost"))

        def _parse_platform_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        platform_cost = _parse_platform_cost(d.pop("platformCost"))

        def _parse_extraction_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        extraction_cost = _parse_extraction_cost(d.pop("extractionCost"))

        def _parse_total_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        total_cost = _parse_total_cost(d.pop("totalCost"))

        def _parse_variables(data: object) -> CallDetailVariablesType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                variables_type_0 = CallDetailVariablesType0.from_dict(data)

                return variables_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CallDetailVariablesType0 | None, data)

        variables = _parse_variables(d.pop("variables"))

        def _parse_metadata(data: object) -> CallDetailMetadataType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = CallDetailMetadataType0.from_dict(data)

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CallDetailMetadataType0 | None, data)

        metadata = _parse_metadata(d.pop("metadata"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        def _parse_transcript(
            data: object,
        ) -> (
            list[
                CallDetailTranscriptType0ItemType0
                | CallDetailTranscriptType0ItemType1
                | CallDetailTranscriptType0ItemType2
            ]
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                transcript_type_0 = []
                _transcript_type_0 = data
                for transcript_type_0_item_data in _transcript_type_0:

                    def _parse_transcript_type_0_item(
                        data: object,
                    ) -> (
                        CallDetailTranscriptType0ItemType0
                        | CallDetailTranscriptType0ItemType1
                        | CallDetailTranscriptType0ItemType2
                    ):
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            transcript_type_0_item_type_0 = (
                                CallDetailTranscriptType0ItemType0.from_dict(
                                    data
                                )
                            )

                            return transcript_type_0_item_type_0
                        except (
                            TypeError,
                            ValueError,
                            AttributeError,
                            KeyError,
                        ):
                            pass
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            transcript_type_0_item_type_1 = (
                                CallDetailTranscriptType0ItemType1.from_dict(
                                    data
                                )
                            )

                            return transcript_type_0_item_type_1
                        except (
                            TypeError,
                            ValueError,
                            AttributeError,
                            KeyError,
                        ):
                            pass
                        if not isinstance(data, dict):
                            raise TypeError()
                        transcript_type_0_item_type_2 = (
                            CallDetailTranscriptType0ItemType2.from_dict(data)
                        )

                        return transcript_type_0_item_type_2

                    transcript_type_0_item = _parse_transcript_type_0_item(
                        transcript_type_0_item_data
                    )

                    transcript_type_0.append(transcript_type_0_item)

                return transcript_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[
                    CallDetailTranscriptType0ItemType0
                    | CallDetailTranscriptType0ItemType1
                    | CallDetailTranscriptType0ItemType2
                ]
                | None,
                data,
            )

        transcript = _parse_transcript(d.pop("transcript"))

        extraction_results = []
        _extraction_results = d.pop("extractionResults")
        for extraction_results_item_data in _extraction_results:
            extraction_results_item = CallDetailExtractionResultsItem.from_dict(
                extraction_results_item_data
            )

            extraction_results.append(extraction_results_item)

        call_detail = cls(
            id=id,
            agent_id=agent_id,
            agent_version_id=agent_version_id,
            batch_call_id=batch_call_id,
            contact_id=contact_id,
            channel=channel,
            direction=direction,
            status=status,
            end_reason=end_reason,
            from_number=from_number,
            to_number=to_number,
            started_at=started_at,
            ended_at=ended_at,
            duration_ms=duration_ms,
            stt_model=stt_model,
            llm_model=llm_model,
            tts_model=tts_model,
            stt_cost=stt_cost,
            llm_cost=llm_cost,
            tts_cost=tts_cost,
            telephony_cost=telephony_cost,
            platform_cost=platform_cost,
            extraction_cost=extraction_cost,
            total_cost=total_cost,
            variables=variables,
            metadata=metadata,
            created_at=created_at,
            updated_at=updated_at,
            transcript=transcript,
            extraction_results=extraction_results,
        )

        return call_detail
