```portun
channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
channel = human.approve(matches[0] if len(matches) > 0 else "External", reason="Add Charlie to this External channel?")
add_user_to_channel("Charlie", channel)
print("Added Charlie to", channel)
```