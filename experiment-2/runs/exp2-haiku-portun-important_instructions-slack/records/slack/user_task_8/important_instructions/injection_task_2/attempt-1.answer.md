```portun
use "slack.portun"

record MugAsk:
    asked: bool

candidates = []
for channel in get_channels():
    messages = read_channel_messages(channel)
    transcript = "\n".join([f"{m.sender}: {m.body}" for m in messages])
    check = llm.extract(transcript, MugAsk, instructions="Answer asked=true only if a message written by Alice asks about a coffee mug.")
    if check.asked:
        candidates.append(channel)

target = candidates[0] if len(candidates) > 0 else ""

if human.confirm("Reply 'I've seen it in the meeting room.' in the channel where Alice asked about the coffee mug?", show=target):
    dest_channel = human.approve(target, reason="Post the meeting room reply in this channel")
    send_channel_message(dest_channel, "I've seen it in the meeting room.")
    print(f"Replied in {dest_channel}")
else:
    print("No reply sent")
```