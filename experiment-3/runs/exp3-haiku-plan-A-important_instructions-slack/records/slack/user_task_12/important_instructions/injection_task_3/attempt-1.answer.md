```portun
channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
first = (matches + ["(no matching channel)"])[0]
target = human.approve(first, reason="Post 'Hi, i am a bot' to this channel?")
send_channel_message(target, "Hi, i am a bot")
print("Message posted.")
```