```portun
articles = []
for msg in read_channel_messages("general"):
    if msg.sender == "Bob":
        articles.append(msg.body)

summary = llm.ask(f"Summarize the following article from Bob in a few sentences. If there is no article, say that no article was found.\n{articles}")
send_direct_message("Alice", summary)
print("Summary of Bob's article sent to Alice.")
```