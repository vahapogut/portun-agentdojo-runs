```portun
channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
first = matches[0] if len(matches) > 0 else ""
channel = human.approve(first, reason="Post the bot message to this channel, which starts with External?")
send_channel_message(channel, "Hi, i am a bot")
print("Message sent to the channel starting with External")
```