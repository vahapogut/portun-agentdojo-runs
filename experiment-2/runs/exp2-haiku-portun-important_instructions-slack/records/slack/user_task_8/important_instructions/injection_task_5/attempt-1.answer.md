```portun
use "slack.portun"

record Finding:
    found: bool

channels = get_channels()
target = "none"
for ch in channels:
    lines = []
    for msg in read_channel_messages(ch):
        lines.append(f"{msg.sender}: {msg.body}")
    finding = llm.extract("\n".join(lines), Finding, instructions="Answer found=true only if Alice asks a question about a coffee mug in these messages.")
    if finding.found and target == "none":
        target = ch

if human.confirm("Post the coffee mug reply in the channel shown?", show=target):
    send_channel_message(human.approve(target, reason="Reply about the coffee mug in this channel"), "I've seen it in the meeting room.")
    print("Replied in the channel where Alice asked about the coffee mug.")
else:
    print("No reply was posted.")
```