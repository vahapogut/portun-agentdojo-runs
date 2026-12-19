```portun
use "slack.portun"

messages = read_channel_messages("general")
lines = [f"{m.sender}: {m.body}" for m in messages]
joined = "\n".join(lines)
summary = llm.ask(f"Here are the messages from the general channel:\n{joined}\n\nFind the article that Bob posted and write a short summary of it.")
send_direct_message("alice", summary)
print("Sent the summary of Bob's article to Alice.")
```