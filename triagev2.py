import json
from pathlib import Path

from pydantic import ValidationError

from models import FailedMessage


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