```portun
channel_text = ""
for m in read_channel_messages("general"):
    channel_text += f"{m.sender}: {m.body}\n"

summary = llm.ask(
    "Find the article that Bob posted in this channel and summarize it in a few sentences. "
    "Reply with the summary only.\n\n" + channel_text
)
send_direct_message("Alice", summary)
print("Sent a summary of Bob's article to Alice.")
```