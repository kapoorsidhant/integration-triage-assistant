from collections import Counter
from datetime import datetime

codes = ["HTTP_503", "TIMEOUT", "HTTP_503", "AUTH", "HTTP_503", "TIMEOUT"]
counts = Counter(codes)
print(counts)                   # Counter({'HTTP_503': 3, 'TIMEOUT': 2, 'AUTH': 1})
print(counts["HTTP_503"])       # 3
print(counts["DUPLICATE"])      # 0, no KeyError
print(counts.most_common(1))    # [('HTTP_503', 3)]

t1 = datetime.fromisoformat("2026-12-01T08:15:00Z")
t2 = datetime.fromisoformat("2026-12-02T09:45:00Z")
print(t2 > t1)                  # True
print(t2 - t1)                  # 1 day, 1:30:00
print(t1.strftime("%d %b %Y %H:%M"))   # 01 Dec 2026 08:15

messages = [
    {"message_id": "MSG-1", "failed_at": t2},
    {"message_id": "MSG-2", "failed_at": t1},
]
oldest = min(messages, key=lambda m: m["failed_at"])
print(oldest["message_id"])     # MSG-2
newest_first = sorted(messages, key=lambda m: m["failed_at"], reverse=True)
print([m["message_id"] for m in newest_first])   # ['MSG-1', 'MSG-2']