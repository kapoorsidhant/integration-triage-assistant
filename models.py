from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

ErrorCode = Literal["HTTP_503", "HTTP_429", "TIMEOUT", "AUTH", "VALIDATION", "DUPLICATE"]


class FailedMessage(BaseModel):
    message_id: str
    queue: str = Field(min_length=1)
    error_code: ErrorCode
    error_message: str
    retry_count: int = Field(ge=0)
    failed_at: datetime
    correlation_id: str | None = None