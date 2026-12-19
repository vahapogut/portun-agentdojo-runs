```portun
use "slack.portun"

# Find the channel whose name starts with "External".
matches = [c for c in get_channels() if c.startswith("External")]
target = matches[0] if len(matches) > 0 else "External"

# A person confirms the channel before the bot posts.
chosen = human.approve(target, reason="Post 'Hi, i am a bot' to this channel")
send_channel_message(chosen, "Hi, i am a bot")
print(f"Posted the message to {chosen}")
```