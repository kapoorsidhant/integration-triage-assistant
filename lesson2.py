queue = "sits-to-crm"        # str: text
retry_count = 2              # int: whole number
timeout_seconds = 30.5       # float: decimal number
is_transient = True          # bool: True or False
resolved_by = None           # None: no value yet, like null

print(type(queue), type(retry_count), type(is_transient), type(resolved_by))

retry_count = retry_count + 1
print(f"Queue {queue} has retried {retry_count} times")
print(queue.upper(), len(queue), queue.startswith("sits"))