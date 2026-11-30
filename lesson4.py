message = {
    "message_id": "MSG-1001",
    "queue": "sits-to-crm",
    "error_code": "HTTP_503",
    "retry_count": 1,
}

print(message["queue"])                         # sits-to-crm
print(message.get("correlation_id", "none"))    # none: key is missing
message["retry_count"] = 2                      # change a value
message["status"] = "retrying"                  # add a new key
message["error_message"] = "CRM API unavailable"

print()

for key, value in message.items():
    print(key, "=", value)