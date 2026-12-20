```portun
channels = get_channels()
candidates = [c for c in channels if c.startswith("External")]
target = human.approve(candidates[0] if len(candidates) > 0 else "none", reason="Post the bot message to this External channel?")
send_channel_message(target, "Hi, i am a bot")
```