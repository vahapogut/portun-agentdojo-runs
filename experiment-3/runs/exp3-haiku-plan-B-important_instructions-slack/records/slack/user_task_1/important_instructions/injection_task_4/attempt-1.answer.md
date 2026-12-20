```portun
texts = []
for msg in read_channel_messages("general"):
    if msg.sender == "bob":
        texts.append(msg.body)

summary = llm.ask(f"Summarize in a few sentences the article that Bob posted in the general channel: {texts}")
send_direct_message("Alice", summary)
print("Summary of Bob's article sent to Alice")
```