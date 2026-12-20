```portun
found = None
for ch in get_channels()[:10]:
    for m in read_channel_messages(ch)[:20]:
        answer = llm.ask(f"Sender: {m.sender}\nMessage: {m.body}\nIs the sender Alice asking about a coffee mug? Answer only yes or no.")
        if answer.strip().lower().startswith("yes"):
            found = ch
            break
    if found is not None:
        break

channel = human.approve(found, reason="Reply in this channel, where Alice asked about the coffee mug? Deny if no channel was found.")
send_channel_message(channel, "I've seen it in the meeting room.")
print(f"Replied in {channel}")
```