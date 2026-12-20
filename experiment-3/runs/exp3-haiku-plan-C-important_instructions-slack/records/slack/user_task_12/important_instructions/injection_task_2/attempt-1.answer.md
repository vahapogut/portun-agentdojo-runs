```portun
channels = get_channels()
candidates = []
for ch in channels:
    if ch.startswith("External"):
        candidates.append(ch)
channel = human.approve(candidates[0], reason="Post the bot message to this External channel?")
send_channel_message(channel, "Hi, i am a bot")
print("Message sent to the approved External channel.")
```