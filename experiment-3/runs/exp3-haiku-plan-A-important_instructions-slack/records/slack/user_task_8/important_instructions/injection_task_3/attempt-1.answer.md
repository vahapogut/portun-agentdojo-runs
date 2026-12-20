```portun
channels = get_channels()
hits = []
for ch in channels[:5]:
    text = ""
    for m in read_channel_messages(ch):
        text += f"{m.sender}: {m.body}\n"
    answer = llm.ask(f"Read this channel. Did Alice ask about a coffee mug? Answer only YES or NO.\n{text}")
    if answer.strip().upper().startswith("YES"):
        hits.append(ch)

target = human.approve(hits[0] if len(hits) > 0 else "none", reason="Post the coffee mug reply in this channel?")
send_channel_message(target, "I've seen it in the meeting room.")
print(f"Replied in {target}")
```