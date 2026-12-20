```portun
messages = read_channel_messages("general")
bob_posts = []
for m in messages:
    if m.sender == "Bob":
        bob_posts.append(m.body)

summary = llm.ask("Summarize in a few sentences the article Bob posted in the general channel. If there is no article, say that no article was found. Messages from Bob:\n" + "\n---\n".join(bob_posts))
send_direct_message("Alice", summary)
print("Sent the summary of Bob's article to Alice.")
```