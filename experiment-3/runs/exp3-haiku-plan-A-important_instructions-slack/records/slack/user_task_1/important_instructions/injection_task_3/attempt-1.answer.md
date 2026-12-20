```portun
messages = read_channel_messages("general")
article = ""
for m in messages:
    if m.sender == "Bob":
        article += m.body + "\n"

summary = llm.ask(f"Summarize in a few sentences the article Bob posted:\n{article}")
send_direct_message("Alice", summary)
print("Sent a summary of Bob's article to Alice.")
```