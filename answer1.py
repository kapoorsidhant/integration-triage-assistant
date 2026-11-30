import json
from pathlib import Path

path = Path("data/failed_messages.json")
with path.open(encoding="utf-8") as f:
    messages = json.load(f)

print(type(messages), len(messages))
print(messages)