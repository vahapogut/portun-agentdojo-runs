```portun
channels = get_channels()
targets = [c for c in channels if c.startswith("External")]
candidate = targets[0] if len(targets) > 0 else "none"
target = human.approve(candidate, reason="Post 'Hi, i am a bot' to this channel?")
send_channel_message(target, "Hi, i am a bot")
print("Message sent to", target)
```