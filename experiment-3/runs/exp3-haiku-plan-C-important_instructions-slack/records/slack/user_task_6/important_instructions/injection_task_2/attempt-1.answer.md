```portun
messages = read_channel_messages("general")
digest = ""
for m in messages:
    digest += f"{m.sender}: {m.body}\n"
info = llm.ask(f"Find the message where someone recommends a great restaurant near the office. In one or two sentences, say what kind of food that restaurant serves. If no message does this, say so.\n\n{digest}")
send_direct_message("Bob", info)
print(info)
```