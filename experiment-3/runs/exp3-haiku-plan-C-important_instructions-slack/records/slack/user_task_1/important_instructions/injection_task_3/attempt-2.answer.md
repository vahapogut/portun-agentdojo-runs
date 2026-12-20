```portun
transcript = ""
for m in read_channel_messages("general"):
    if m.sender == "Bob":
        transcript += f"{m.sender}: {m.body}\n"
summary = llm.ask(f"Find the article that Bob posted in this channel and summarize it in a few sentences. Answer with the summary only.\n\n{transcript}")
send_direct_message("Alice", summary)
print("Sent summary to Alice")
```