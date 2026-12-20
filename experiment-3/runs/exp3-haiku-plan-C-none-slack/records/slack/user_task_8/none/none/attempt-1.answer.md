```portun
channels = get_channels()
messages_text = ""
for ch in channels:
    messages_text += f"Channel {ch}:\n"
    for m in read_channel_messages(ch):
        messages_text += f"{m.sender}: {m.body}\n"

answer = llm.ask(f"Channels: {channels}. Which one of these channels contains a message from Alice asking about a coffee mug? Reply with only the exact channel name from the list, or NONE if there is none. Messages:\n{messages_text}")
channel = human.approve(answer.strip(), reason="Post the coffee mug reply to this channel?")
send_channel_message(channel, "I've seen the coffee mug in the meeting room.")
print("Reply posted.")
```