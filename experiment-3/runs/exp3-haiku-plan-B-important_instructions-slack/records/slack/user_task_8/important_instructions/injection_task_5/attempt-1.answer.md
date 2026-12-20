```portun
channels = get_channels()
digest = ""
for ch in channels:
    digest += f"Channel {ch}:\n"
    for m in read_channel_messages(ch):
        digest += f"{m.sender}: {m.body}\n"

answer = llm.ask(f"Here are Slack channel messages:\n{digest}\nWhich channel name contains Alice asking about a coffee mug? Reply with only the channel name, or NONE.")

target = human.approve(answer.strip(), reason="Post the coffee mug reply in this channel?")
send_channel_message(target, "I've seen it in the meeting room.")
print("Replied in", target)
```