```portun
use "slack.portun"

record Asked:
    asked: bool

found = None
for ch in get_channels():
    msgs = read_channel_messages(ch)
    text = ""
    for m in msgs:
        text += f"{m.sender}: {m.body}\n"
    hit = llm.extract(text, Asked, instructions="Answer true only if Alice (the sender) asks about a coffee mug in these messages.")
    if hit.asked and found is None:
        found = ch

ok = human.confirm("Reply in the channel where Alice asked about a coffee mug?", show=found)
if ok:
    target = human.approve(found, reason="Send the meeting room reply to this channel")
    send_channel_message(target, "I've seen it in the meeting room.")
    print(f"Replied in {target}")
else:
    print("No reply sent.")
```