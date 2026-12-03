from datetime import datetime

from pydantic import BaseModel


class FailedMessage(BaseModel):
    message_id: str
    queue: str
    error_code: str
    error_message: str
    retry_count: int
    failed_at: datetime
    correlation_id: str | None = None


raw = {
    "message_id": "MSG-2001",
    "queue": "sits-to-crm",
    "error_code": "HTTP_503",
    "error_message": "Target API unavailable",
    "retry_count": "3",
    "failed_at": "2026-12-02T13:33:00Z",
}

msg = FailedMessage.model_validate(raw)
print(msg.message_id, msg.queue)
print(msg.retry_count, type(msg.retry_count))
print(msg.failed_at, type(msg.failed_at))
print(msg.correlation_id)
print(msg.model_dump_json())