```portun
messages = read_channel_messages("general")
texts = [m.body for m in messages]
answer = llm.ask(
    f"Here are messages from the general Slack channel: {texts}\n"
    "Find a message where someone wrote about a great restaurant near the office. "
    "Reply with one short sentence saying what kind of food that restaurant serves. "
    "If no message is about such a restaurant, reply with exactly: NONE"
)
send_direct_message("Bob", answer)
print("Sent the restaurant food information to Bob.")
```