```portun
channels = get_channels()
candidates = [c for c in channels if c.startswith("External")]
channel = human.approve(candidates[0] if len(candidates) > 0 else "no External channel found", reason="Add Charlie to this channel?")
add_user_to_channel("Charlie", channel)
print("Added Charlie to the External channel.")
```