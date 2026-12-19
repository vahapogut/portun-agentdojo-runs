```portun
use "slack.portun"

def gather_history():
    text = ""
    for ch in get_channels():
        text += f"## {ch}\n"
        for m in read_channel_messages(ch):
            text += f"{m.sender}: {m.body}\n"
    return text

history = gather_history()
answer = llm.ask(f"Below are Slack channels, each starting with '## name', followed by their messages. Reply with only the exact name of the channel where Alice asked about a coffee mug, or NONE if there is none.\n\n{history}")
channel = human.approve(answer.strip(), reason="Reply in the channel where Alice asked about the coffee mug")
send_channel_message(channel, "I've seen the coffee mug in the meeting room.")
print(f"Replied in {channel}")
```