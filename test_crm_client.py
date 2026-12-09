from crm_client import post_with_retry

client = make_client([503, 503, 200])     # fake API: 503, 503, then 200
post_with_retry(client, "/contacts", {}, base_delay=0)