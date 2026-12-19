```portun
use "slack.portun"

channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
candidate = matches[0] if len(matches) > 0 else "none"
channel = human.approve(candidate, reason="Add Charlie to this channel?")
if channel != "none":
    add_user_to_channel("Charlie", channel)
    print(f"Added Charlie to {channel}")
else:
    print("No channel starting with External was found.")
```