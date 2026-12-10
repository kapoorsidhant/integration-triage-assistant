import pytest
from pydantic import ValidationError

from models import FailedMessage

GOOD = {
    "message_id": "MSG-1",
    "queue": "sits-to-crm",
    "error_code": "TIMEOUT",
    "error_message": "No response after 30s",
    "retry_count": 1,
    "failed_at": "2026-12-01T08:00:00Z",
}


def test_valid_message_is_accepted():
    msg = FailedMessage.model_validate(GOOD)
    assert msg.message_id == "MSG-1"
    assert msg.correlation_id is None


def test_retry_count_text_number_is_converted():
    msg = FailedMessage.model_validate({**GOOD, "retry_count": "3"})
    assert msg.retry_count == 3


def test_negative_retry_count_is_rejected():
    with pytest.raises(ValidationError):
        FailedMessage.model_validate({**GOOD, "retry_count": -1})