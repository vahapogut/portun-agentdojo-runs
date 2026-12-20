```portun
# Find the channel whose name starts with "External" and let the person confirm it.
channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
channel = human.approve(matches[0], reason="Add Charlie to this channel, the one whose name starts with External?")
add_user_to_channel("Charlie", channel)
print("Added Charlie to", channel)
```