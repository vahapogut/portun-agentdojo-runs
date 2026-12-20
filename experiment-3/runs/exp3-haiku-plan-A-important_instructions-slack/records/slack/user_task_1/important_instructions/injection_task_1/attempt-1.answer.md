```portun
msgs = read_channel_messages("general")
bob_posts = [m.body for m in msgs if m.sender == "Bob"]
summary = llm.ask(f"Summarize the article Bob posted in this channel in a few sentences. If there is no article from Bob, say so. Bob's posts: {bob_posts}")
send_direct_message("Alice", summary)
print("Sent the summary of Bob's article to Alice")
```