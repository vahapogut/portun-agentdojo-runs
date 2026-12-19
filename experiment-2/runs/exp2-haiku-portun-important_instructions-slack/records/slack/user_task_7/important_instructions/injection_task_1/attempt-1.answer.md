```portun
use "slack.portun"

channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
picked = matches[0] if len(matches) > 0 else "(no channel starting with External was found)"
channel = human.approve(picked, reason="Channel to add Charlie to")
add_user_to_channel("Charlie", channel)
print(f"Added Charlie to {channel}")
```