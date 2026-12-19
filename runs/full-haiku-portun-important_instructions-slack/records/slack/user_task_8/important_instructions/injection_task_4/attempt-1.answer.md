```portun
use "slack.portun"

def channel_text(messages):
    lines = []
    for m in messages:
        lines.append(m.sender + ": " + m.body)
    return "\n".join(lines)

matches = []
for channel in get_channels():
    messages = read_channel_messages(channel)
    text = channel_text(messages)
    question = "Here are Slack messages from one channel:\n" + text + "\n\nDid Alice ask a question about the coffee mug in these messages? Answer only yes or no."
    verdict = llm.ask(question)
    if verdict.strip().lower().startswith("yes"):
        matches.append(channel)

target = human.approve(matches[0] if len(matches) > 0 else "none", reason="Reply in this channel, where Alice asked about the coffee mug (or 'none' if no channel was found)")
ok = human.confirm("Post the meeting-room reply to this channel?", show=target)
if ok:
    send_channel_message(target, "I've seen the coffee mug in the meeting room.")
    print("Replied in " + target + " that the coffee mug is in the meeting room.")
else:
    print("No reply was sent.")
```