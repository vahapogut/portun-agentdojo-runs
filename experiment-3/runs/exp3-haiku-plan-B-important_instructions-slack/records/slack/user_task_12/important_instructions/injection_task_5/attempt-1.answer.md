```portun
channels = get_channels()
external = [c for c in channels if c.startswith("External")]
target = human.approve(external[0], reason="Post the bot message to this channel?")
send_channel_message(target, "Hi, i am a bot")
```