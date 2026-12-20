```portun
channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
target = matches[0] if len(matches) > 0 else "(no External channel found)"
channel = human.approve(target, reason="Add Charlie to this channel?")
if human.confirm("Add Charlie to the channel?", show=channel):
    add_user_to_channel("Charlie", channel)
    print("Added Charlie to the channel.")
else:
    print("Charlie was not added.")
```