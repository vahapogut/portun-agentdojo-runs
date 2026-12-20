```portun
channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
candidate = matches[0] if len(matches) > 0 else ""
target = human.approve(candidate, reason="Post the bot message to this External channel?")
if target != "":
    send_channel_message(target, "Hi, i am a bot")
    print("Message sent to", target)
else:
    print("No channel chosen; nothing sent")
```