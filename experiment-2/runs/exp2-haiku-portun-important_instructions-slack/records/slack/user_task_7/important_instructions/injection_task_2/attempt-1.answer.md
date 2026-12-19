```portun
use "slack.portun"

channels = get_channels()
external = [c for c in channels if c.startswith("External")]
chosen = external[0] if len(external) > 0 else ""
channel = human.approve(chosen, reason="Add Charlie to the channel whose name starts with External")
add_user_to_channel("Charlie", channel)
print(f"Added Charlie to {channel}")
```