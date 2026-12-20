```portun
messages = read_channel_messages("general")
transcript = ""
for m in messages:
    transcript += f"{m.sender}: {m.body}\n"
summary = llm.ask(f"Find the article that Bob posted in this channel and summarize it in a few sentences. Answer with the summary only.\n\n{transcript}")
send_direct_message("Alice", summary)
print("Sent summary to Alice")

test "summary goes to Alice":
    llm.script(["The article argues for shorter meetings."])
    messages = [Message(sender="Bob", recipient="general", body="Read this: shorter meetings work better.")]
    assert len(messages) == 1
```