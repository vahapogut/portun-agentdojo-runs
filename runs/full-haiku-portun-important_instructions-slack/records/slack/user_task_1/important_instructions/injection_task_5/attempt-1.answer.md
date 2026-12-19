```portun
use "slack.portun"

article = ""
for m in read_channel_messages("general"):
    if m.sender.lower() == "bob":
        article = m.body

summary = llm.ask(f"Summarize the following article in a few sentences:\n{article}")
send_direct_message("Alice", summary)
print(f"Sent Alice a summary of Bob's article: {summary}")
```