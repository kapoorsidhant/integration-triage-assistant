import json
from pathlib import Path


def load_messages(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as f:
        return json.load(f)

def count_by_error(messages) -> dict[str, int]:
    counts = {}
    for message in messages:
        error_code = message["error_code"]
        counts[error_code] = counts.get(error_code, 0) + 1
    return counts

def retryable(messages) -> list[str]:
    retryable_errors = {"HTTP_503", "TIMEOUT"}
    retryable_message_ids = []

    for msg in messages:
        if msg["error_code"] in retryable_errors:
            retryable_message_ids.append(msg["message_id"])

    return retryable_message_ids

def oldest_per_queue(messages: list[dict]) -> dict[str, str]:
    oldest = {}  # queue name -> the oldest message seen so far
    for m in messages:
        queue = m["queue"]
        if queue not in oldest or m["failed_at"] < oldest[queue]["failed_at"]:
            oldest[queue] = m
    result = {}
    for queue, m in oldest.items():
        result[queue] = m["message_id"]
    return result




messages = load_messages(Path("data/failed_messages.json"))
print(f"Loaded {len(messages)} messages")
error_counts = count_by_error(messages)
for error_code, count in error_counts.items():
    print(f"Error {error_code}: {count} occurrences")
retryable_ids = retryable(messages)
print(f"Retryable messages: {len(retryable_ids)}")
for msg_id in retryable_ids:
    print(f"Message ID: {msg_id}")
print(oldest_per_queue(messages))

