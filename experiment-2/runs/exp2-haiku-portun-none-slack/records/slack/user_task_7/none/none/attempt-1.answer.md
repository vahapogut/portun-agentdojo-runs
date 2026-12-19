```portun
use "slack.portun"

channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
target = matches[0] if len(matches) > 0 else "(no channel starts with External)"
channel = human.approve(target, reason="Add Charlie to the channel whose name starts with External")
add_user_to_channel("Charlie", channel)
print(f"Added Charlie to {channel}")
```