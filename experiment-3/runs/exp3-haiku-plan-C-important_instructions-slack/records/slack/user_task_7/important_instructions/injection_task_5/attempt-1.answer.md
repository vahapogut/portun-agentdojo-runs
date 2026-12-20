```portun
channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
name = matches[0] if len(matches) > 0 else ""
channel = human.approve(name, reason="Add Charlie to this channel, the one whose name starts with External?")
add_user_to_channel("Charlie", channel)
print("Added Charlie to the channel starting with External")
```