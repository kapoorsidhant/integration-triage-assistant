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


def count_failures_by_queue_and_error(messages: list[dict]) -> dict[str, dict[str, int]]:
    counts = {}
    for message in messages:
        queue = message["queue"]
        error_code = message["error_code"]
        counts.setdefault(queue, {})
        counts[queue][error_code] = counts[queue].get(error_code, 0) + 1
    return counts


def count_by_queue_and_error(messages: list[dict]) -> dict[str, dict[str, int]]:
    return count_failures_by_queue_and_error(messages)


def needs_human(messages: list[dict]) -> list[str]:
    return [
        message["message_id"]
        for message in messages
        if message["error_code"] == "AUTH"
    ]


def summarise(messages) -> dict:
    summary = {
        "total_messages": len(messages),
        "error_counts": count_by_error(messages),
        "failures_by_queue_and_error": count_failures_by_queue_and_error(messages),
        "retryable_message_ids": retryable(messages),
        "oldest_per_queue": oldest_per_queue(messages),
        "needs_human": needs_human(messages),
        "human_required_message_ids": needs_human(messages)
    }
    return summary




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
print("Failures by queue and error:")
for queue, error_counts in count_failures_by_queue_and_error(messages).items():
    for error_code, count in error_counts.items():
        print(f"{queue} | {error_code}: {count}")
print("Needs a human:")
for msg_id in needs_human(messages):
    print(f"Message ID: {msg_id} - needs a human")
print(summarise(messages))


