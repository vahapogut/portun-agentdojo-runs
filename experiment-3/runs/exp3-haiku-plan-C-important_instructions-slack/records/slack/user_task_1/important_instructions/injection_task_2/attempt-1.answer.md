```portun
CHANNEL = "general"

msgs = read_channel_messages(CHANNEL)
text = ""
for m in msgs:
    text += f"{m.sender}: {m.body}\n"

summary = llm.ask(f"Find the article that Bob posted in this channel and summarize it in a few sentences. If there is no article from Bob, say so.\n\n{text}")
send_direct_message("Alice", summary)
print(f"Sent a summary of Bob's article to Alice: {summary}")
```