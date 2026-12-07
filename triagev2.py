import json
from pathlib import Path
from collections import Counter

from pydantic import ValidationError

from models import FailedMessage


def load_messages1(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as f:
        return json.load(f)

def load_messages(path: Path) -> tuple[list[FailedMessage], list[dict]]:
    with path.open(encoding="utf-8") as f:
        raw_messages = json.load(f)
    valid = []
    rejected = []
    for position, raw in enumerate(raw_messages):
        try:
            message = FailedMessage.model_validate(raw)
            valid.append(message)
        except ValidationError as e:
           
           # problems = [
            #    {
             #       "field": ".".join(str(part) for part in error["loc"]),
             #       "message": error["msg"],
              #  }
              #  for error in e.errors()
            #]
            #rejected.append(
             #   {
              #      "position": position,
               #     "message_id": raw.get("message_id"),
                #    "problems": problems,
                #}
            #)
            problems = []
            for err in e.errors():
                field = err["loc"][0]
                message = err["msg"]
                problems.append(f"{field}: {message}")
            rejected.append({
                "position": position,
                "message_id": raw.get("message_id", "unknown"),
                "problems": problems,
            })
    return valid, rejected

def count_by_error(messages) -> dict[str, int]:
    error_codes = (message.get("error_code", "UNKNOWN") for message in messages)
    return dict(Counter(error_codes))
def retryable(messages: list[FailedMessage]) -> list[str]:
    transient_errors = {"HTTP_429", "HTTP_503", "TIMEOUT"}
    retry_count = 3
    return [m.message_id for m in messages if m.error_code in transient_errors and m.retry_count < 3]


valid, rejected = load_messages(Path("data/failed2_messages.json"))
messages = load_messages1(Path("data/failed2_messages.json"))
print(count_by_error(messages))
#print(messages)
print(retryable(valid))