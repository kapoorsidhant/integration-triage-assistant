import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment

response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=20,
    messages=[
        {"role": "user", "content": "What is the difference between Azure Service Bus queues and topics?"},
    ],
)

# The reply is a list of content blocks. Print only the text ones.
for block in response.content:
    if block.type == "text":
        print(block.text)

print("stop_reason:", response.stop_reason)
print("tokens in/out:", response.usage.input_tokens, response.usage.output_tokens)