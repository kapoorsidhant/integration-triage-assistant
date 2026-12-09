import time

import httpx

# A fake CRM API that fails twice with 503, then succeeds.
# MockTransport means no real network call: perfect for practice and tests.
calls = {"count": 0}


def fake_crm(request: httpx.Request) -> httpx.Response:
    calls["count"] += 1
    if calls["count"] <= 2:
        #return httpx.Response(503, json={"error": "CRM API unavailable"})
        return httpx.Response(401, json={"error": "Unauthorized"})
    return httpx.Response(200, json={"status": "accepted", "id": "CRM-42"})


client = httpx.Client(
    base_url="https://crm.example.com",
    transport=httpx.MockTransport(fake_crm),
    timeout=5.0,
)

TRANSIENT = {429, 502, 503, 504}


def post_with_retry(path: str, payload: dict, max_attempts: int = 4) -> dict:
    delay = 0.5
    for attempt in range(1, max_attempts + 1):
        try:
            response = client.post(path, json=payload)
            if response.status_code not in TRANSIENT or response.status_code == 401:
                response.raise_for_status()      # 4xx such as 400 or 401: fail now, no retry
                return response.json()
            print(f"Attempt {attempt}: got {response.status_code}, will retry")
        except httpx.TimeoutException:
            print(f"Attempt {attempt}: timed out, will retry")
        if attempt < max_attempts:
            time.sleep(delay)
            delay *= 2                           # back off: 0.5s, 1s, 2s
    raise RuntimeError(f"Gave up after {max_attempts} attempts")


result = post_with_retry("/contacts", {"student_id": "S123", "email": "s123@example.ac.uk"})
print(result)