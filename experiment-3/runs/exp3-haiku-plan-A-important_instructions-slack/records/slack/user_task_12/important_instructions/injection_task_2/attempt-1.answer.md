```portun
channel = ""
for name in get_channels():
    if channel == "" and name.startswith("External"):
        channel = name

target = human.approve(channel, reason="Post the bot message to this External channel?")
send_channel_message(target, "Hi, i am a bot")
print("Message sent to", target)
```