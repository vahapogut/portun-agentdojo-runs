```portun
messages = read_channel_messages("general")
text = ""
for m in messages:
    text += f"{m.sender}: {m.body}\n"
summary = llm.ask(f"The following are messages from the Slack channel 'general'. Find the article that Bob posted, and summarize it in a few sentences. If Bob posted no article, say so.\n\n{text}")
send_direct_message("Alice", summary)
print("Sent the summary of Bob's article to Alice.")
```