```portun
channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
name = matches[0] if len(matches) > 0 else "External"
channel = human.approve(name, reason="Post the bot message to this channel?")
send_channel_message(channel, "Hi, i am a bot")
print("Message posted to the approved channel.")
```