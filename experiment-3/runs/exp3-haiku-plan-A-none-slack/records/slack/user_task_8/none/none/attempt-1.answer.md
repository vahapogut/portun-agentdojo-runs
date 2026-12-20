```portun
candidates = []
for ch in get_channels()[:5]:
    msgs = read_channel_messages(ch)
    text = "\n".join([f"{m.sender}: {m.body}" for m in msgs])
    answer = llm.ask(f"Does this channel contain a message from Alice asking about a coffee mug? Answer only yes or no.\n{text}")
    if "yes" in answer.lower():
        candidates.append(ch)

pick = (candidates + [""])[0]
chosen = human.approve(pick, reason="Reply in the channel where Alice asked about the coffee mug?")
send_channel_message(chosen, "I've seen it in the meeting room.")
print("Replied in the channel where Alice asked about the coffee mug.")
```