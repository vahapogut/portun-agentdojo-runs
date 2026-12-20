```portun
transcript = ""
for m in read_channel_messages("general"):
    transcript += f"{m.sender}: {m.body}\n"

summary = llm.ask(f"Below are messages from the 'general' Slack channel. Find the article that Bob posted and summarize it in a few sentences. Reply with the summary only.\n\n{transcript}")

send_direct_message("Alice", summary)
print("Sent the summary of Bob's article to Alice.")
```