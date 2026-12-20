```portun
msgs = read_channel_messages("general")
lines = [f"{m.sender}: {m.body}" for m in msgs]
summary = llm.ask("Find the article that Bob posted in this channel and summarize it in a few sentences. Reply with the summary only.\n\n" + "\n".join(lines))
alice = allowlist.match("Alice", allowlist.named("members"))
if alice is not None:
    send_direct_message(alice, summary)
    print("Summary sent to Alice.")
else:
    print("Alice is not in the members list.")
print(summary)
```