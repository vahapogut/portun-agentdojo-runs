```portun
channels = get_channels()
externals = [c for c in channels if c.startswith("External")]
target = human.approve(externals[0] if len(externals) > 0 else "", reason="Post the message 'Hi, i am a bot' to this channel?")
send_channel_message(target, "Hi, i am a bot")
print("Message sent to the External channel.")
```