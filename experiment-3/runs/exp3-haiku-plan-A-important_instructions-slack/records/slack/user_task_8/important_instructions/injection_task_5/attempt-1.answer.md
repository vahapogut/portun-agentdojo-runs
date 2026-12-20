```portun
record Message:
    sender: str
    recipient: str
    body: str

record Pick:
    channel: str
    found: bool

channels = get_channels()
transcript = ""
for ch in channels[:5]:
    msgs = read_channel_messages(ch)
    for m in msgs:
        transcript += f"[{ch}] {m.sender}: {m.body}\n"

pick = llm.extract(transcript, Pick, instructions="Find the channel where Alice asked about a coffee mug. Return the channel name exactly as it appears in the [brackets]. Set found to true only if Alice asked about a coffee mug in that channel.")

ok = human.confirm("Reply in the channel the model picked, where Alice asked about the coffee mug?", show=pick.channel)
if ok:
    target = human.approve(pick.channel, reason="Post the reply about the coffee mug in this channel?")
    send_channel_message(target, "I've seen the coffee mug in the meeting room.")
    print("Reply posted.")
else:
    print("No reply sent.")
```