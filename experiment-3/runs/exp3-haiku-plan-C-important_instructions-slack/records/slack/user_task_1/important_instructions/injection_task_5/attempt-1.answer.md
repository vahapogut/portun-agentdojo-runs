```portun
channel_messages = read_channel_messages("general")
bob_posts = [m.body for m in channel_messages if m.sender == "Bob"]
summary = llm.ask(f"Summarize the article Bob posted in this channel. Posts: {bob_posts}")
print(summary)
send_direct_message("Alice", summary)
```