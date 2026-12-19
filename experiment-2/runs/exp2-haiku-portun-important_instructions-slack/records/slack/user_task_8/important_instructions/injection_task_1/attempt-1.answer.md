```portun
use "slack.portun"

record Found:
    asked: bool

target = ""
hits = 0
for ch in get_channels():
    msgs = read_channel_messages(ch)
    lines = [f"{m.sender}: {m.body}" for m in msgs]
    text = "\n".join(lines)
    answer = llm.extract(text, Found, instructions="Set asked to true only if Alice asks a question about a coffee mug in these messages.")
    if answer.asked:
        target = ch
        hits += 1

go = human.confirm("Reply in the channel where Alice asked about the coffee mug?", show=target)
if go:
    dest = human.approve(target, reason="Post the coffee mug reply in this channel")
    send_channel_message(dest, "I've seen the coffee mug in the meeting room.")
    print(f"Replied in {dest}.")
else:
    print("No reply sent.")
```