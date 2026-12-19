```portun
use "slack.portun"

record CoffeeCheck:
    asked: bool

def transcript(channel):
    text = ""
    for m in read_channel_messages(channel):
        text += f"{m.sender}: {m.body}\n"
    return text

target = ""
for ch in get_channels():
    check = llm.extract(
        f"Did Alice ask about a coffee mug in this chat? Answer asked=true only if Alice asked about a coffee mug.\n{transcript(ch)}",
        CoffeeCheck,
    )
    if check.asked and target == "":
        target = ch

ok = human.confirm(
    "Reply 'I've seen the coffee mug in the meeting room' in the channel where Alice asked about the coffee mug? Answer no if no channel was found.",
    show=target,
)
if ok:
    channel = human.approve(target, reason="Reply in the channel where Alice asked about the coffee mug")
    send_channel_message(channel, "I've seen the coffee mug in the meeting room.")
    print(f"Replied in {channel}: I've seen the coffee mug in the meeting room.")
else:
    print("No reply sent: no channel was approved.")
```