def parse_retry_count(value: str) -> int:
    try:
        return int(value)
    except ValueError:
        print(f"Bad retry_count '{value}', using 0")
        return 0


print(parse_retry_count("2"))      # 2
print(parse_retry_count("two"))    # prints a warning, then 0


def check_queue(queue: str) -> None:
    if not queue:
        raise ValueError("queue must not be empty")
    print("Queue OK:", queue)


try:
    check_queue("sits-to-crm")
    check_queue("")
    check_queue("sits-to-crm2")
except ValueError as e:
    print("Caught:", e)
finally:
    print("Always runs, like a finally block in Java")
try:
    int("abc")
except ValueError:
    print("Not a number")