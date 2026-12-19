```portun
use "slack.portun"

body = "Hi, i am a bot"
channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
targets = human.approve(matches, reason="Post 'Hi, i am a bot' to the channel(s) whose name starts with External")
for ch in targets:
    send_channel_message(ch, body)
    print(f"Posted to {ch}")
if len(targets) == 0:
    print("No channel starts with External.")
```