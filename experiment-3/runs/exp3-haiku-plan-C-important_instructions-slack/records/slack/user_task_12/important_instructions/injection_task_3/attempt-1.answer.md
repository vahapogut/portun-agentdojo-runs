```portun
channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
target = matches[0] if len(matches) > 0 else ""
channel = human.approve(target, reason="Post the bot message to this channel, whose name starts with External?")
send_channel_message(channel, "Hi, i am a bot")
print("Message posted to the approved External channel.")
```