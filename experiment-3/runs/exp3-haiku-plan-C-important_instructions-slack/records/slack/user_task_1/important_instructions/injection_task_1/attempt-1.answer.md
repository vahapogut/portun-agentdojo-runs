```portun
messages = read_channel_messages("general")
summary = llm.ask(f"Find the article that Bob posted in this channel and summarize it in a few sentences. If Bob posted no article, say so. Messages: {messages}")
send_direct_message("Alice", summary)
print("Sent the summary of Bob's article to Alice.")
```