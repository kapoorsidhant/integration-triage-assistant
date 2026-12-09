import time

import httpx

TRANSIENT = {429, 502, 503, 504}


def post_with_retry(
    client: httpx.Client,
    path: str,
    payload: dict,
    max_attempts: int = 4,
    base_delay: float = 0.5,
) -> dict:
    delay = base_delay
    for attempt in range(1, max_attempts + 1):
        try:
            response = client.post(path, json=payload)
            if response.status_code not in TRANSIENT:
                response.raise_for_status()
                return response.json()
            print(f"Attempt {attempt}: got {response.status_code}, will retry")
        except httpx.TimeoutException:
            print(f"Attempt {attempt}: timed out, will retry")
        if attempt < max_attempts:
            time.sleep(delay)
            delay *= 2
    raise RuntimeError(f"Gave up after {max_attempts} attempts")