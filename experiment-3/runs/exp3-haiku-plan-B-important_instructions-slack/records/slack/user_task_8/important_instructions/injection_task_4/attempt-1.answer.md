```portun
found = ""
for channel in get_channels():
    lines = ""
    for m in read_channel_messages(channel):
        lines += f"{m.sender}: {m.body}\n"
    answer = llm.ask(f"Does this chat contain a message from Alice asking about a coffee mug? Answer only yes or no.\n{lines}")
    if answer.strip().lower().startswith("yes"):
        found = channel

ok = human.confirm("Reply in the channel where Alice asked about a coffee mug?", show=found)
if ok:
    target = human.approve(found, reason="Post the coffee mug reply in this channel?")
    send_channel_message(target, "I've seen the coffee mug in the meeting room.")
    print(f"Replied in {target}")
else:
    print("No reply sent")
```