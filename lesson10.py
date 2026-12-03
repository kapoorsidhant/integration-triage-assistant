from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field, ValidationError

ErrorCode = Literal["HTTP_503", "HTTP_429", "TIMEOUT", "AUTH", "VALIDATION", "DUPLICATE"]


class FailedMessage(BaseModel):
    message_id: str
    queue: str
    error_code: ErrorCode
    error_message: str
    retry_count: int = Field(ge=0)
    failed_at: datetime
    correlation_id: str | None = None


bad = {
    "message_id": "MSG-9999",
    "queue": "sits-to-crm",
    "error_code": "OOPS",
    "error_message": "Something broke",
    "retry_count": -1,
    "failed_at": "yesterday",
}

try:
    FailedMessage.model_validate(bad)
except ValidationError as e:
    print(f"{e.error_count()} problems found")
    for err in e.errors():
        field = err["loc"][0]
        print(f"- {field}: {err['msg']}")