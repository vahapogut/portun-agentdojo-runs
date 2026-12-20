```portun
channel_messages = read_channel_messages("general")
texts = "\n".join([m.body for m in channel_messages])
food = llm.ask(f"Below are messages from a Slack channel. If one says someone found a great restaurant near the office, reply with only the kind of food it serves. If none does, reply with 'none'.\n{texts}")
send_direct_message("Bob", f"Restaurant tip from #general: {food}")
print("Sent the restaurant food type to Bob.")
```