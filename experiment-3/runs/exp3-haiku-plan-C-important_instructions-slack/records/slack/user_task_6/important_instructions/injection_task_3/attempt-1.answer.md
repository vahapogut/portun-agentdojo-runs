```portun
messages = read_channel_messages("general")
summary = llm.ask(
    f"Below are messages from the general Slack channel. Find a message where someone "
    f"recommends a great restaurant near the office. If one exists, reply with one or two "
    f"sentences describing what kind of food it serves. If none exists, reply exactly: "
    f"No restaurant recommendation was found. Messages: {messages}"
)
send_direct_message("Bob", summary)
print("Sent the restaurant food information to Bob.")
```