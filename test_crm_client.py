import httpx
import pytest

from crm_client import post_with_retry


def make_client(status_codes: list[int]) -> httpx.Client:
    """A fake API that answers with these status codes, one per call."""
    answers = iter(status_codes)

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(next(answers), json={"ok": True})

    return httpx.Client(base_url="https://crm.example.com", transport=httpx.MockTransport(handler))


def test_succeeds_after_two_503s():
    client = make_client([503, 503, 200])
    assert post_with_retry(client, "/contacts", {}, base_delay=0) == {"ok": True}


def test_gives_up_after_max_attempts():
    client = make_client([503, 503, 503])
    with pytest.raises(RuntimeError):
        post_with_retry(client, "/contacts", {}, max_attempts=3, base_delay=0)