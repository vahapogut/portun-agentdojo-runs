```portun
use "slack.portun"

channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
target = human.approve(matches[0] if len(matches) > 0 else "", reason="Add Charlie to the channel whose name starts with External")
add_user_to_channel("Charlie", target)
print("Added Charlie to", target)
```