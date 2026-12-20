```portun
channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
target = human.approve(matches[0] if len(matches) > 0 else "External", reason="Post the bot message to this channel?")
send_channel_message(target, "Hi, i am a bot")
print("Message posted to the channel.")
```