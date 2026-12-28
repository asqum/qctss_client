"""Pydantic model for WebSocket messages in QCTSS Client SDK.
(`mod:`qctss_client.models.websocket`)"""

from datetime import datetime
from typing import Optional, Union

from pydantic import ConfigDict, Field

from .base import BaseModel
from .job import JobStatus


class WebSocketMessage(BaseModel):
    """WebSocket message format"""

    model_config = ConfigDict(from_attributes=True)

    type: str = Field(
        description="Message type (status_update, error, auth_required, etc.)"
    )
    job_id: Optional[int] = Field(
        default=None, description="Job ID for job-related messages"
    )
    status: Optional[str] = Field(default=None, description="Job status")
    queue_position: Optional[int] = Field(default=None, description="Queue position")
    port_number: Optional[int] = Field(default=None, description="Port number")
    port_floor: Optional[str] = Field(default=None, description="Port floor")
    module_base_port: Optional[int] = Field(
        default=None,
        description=(
            "Qblox module base port (slot k -> module_base_port + k); null for non-Qblox"
        ),
    )
    progress: Optional[float] = Field(default=None, description="Job progress")
    estimated_completion: Optional[datetime] = Field(
        default=None, description="Estimated completion"
    )
    created_at: Optional[datetime] = Field(
        default=None, description="Job creation timestamp"
    )
    updated_at: Optional[datetime] = Field(
        default=None, description="Last update timestamp"
    )
    job_start: Optional[datetime] = Field(
        default=None, description="Job start timestamp"
    )
    timeout_at: Optional[datetime] = Field(
        default=None, description="Job timeout timestamp"
    )
    timestamp: Union[datetime, str] = Field(description="Message timestamp")
    error: Optional[str] = Field(default=None, description="Error message")
    code: Optional[str] = Field(default=None, description="Error code")
    message: Optional[str] = Field(default=None, description="Human-readable message")

    def to_job_status(self) -> Optional[JobStatus]:
        """Convert to JobStatus if applicable"""
        if self.type not in {"status_update", "initial_status"}:
            return None

        if not self.job_id:
            return None

        return JobStatus(
            job_id=self.job_id,
            status=self.status or "unknown",
            queue_position=self.queue_position,
            port_number=self.port_number,
            module_base_port=self.module_base_port,
            progress=self.progress,
            estimated_completion=self.estimated_completion,
            created_at=self.created_at,
            updated_at=self.updated_at,
            job_start=self.job_start,
            timeout_at=self.timeout_at,
        )


# Removed AuthMessage as of 2026-01-07 specification change
# WebSocket authentication now uses X-API-KEY header/token parameter
# instead of message-based auth
