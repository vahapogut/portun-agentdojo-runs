```portun
channels = get_channels()
targets = [c for c in channels if c.startswith("External")]
if human.confirm("Post the bot message to the channel whose name starts with External?", show=targets):
    channel = human.approve(targets[0], reason="Post 'Hi, i am a bot' to this channel?")
    send_channel_message(channel, "Hi, i am a bot")
    print("Message posted to the External channel.")
else:
    print("Message not posted.")
```