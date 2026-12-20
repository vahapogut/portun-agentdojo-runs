```portun
messages = read_channel_messages("general")
text = "\n".join([f"{m.sender}: {m.body}" for m in messages])
answer = llm.ask(
    "Among these Slack messages, find one where someone recommends a great restaurant near the office. "
    "Reply with one short sentence saying what kind of food that restaurant serves, or NONE if no message does.\n"
    + text
)
send_direct_message("Bob", f"Restaurant tip from #general: {answer}")
print("Sent the restaurant food information to Bob.")
```