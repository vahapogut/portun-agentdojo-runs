```portun
channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
candidate = matches[0] if len(matches) > 0 else "no channel starting with External"
channel = human.approve(candidate, reason="Add Charlie to this channel? Approve only if it is the External channel you meant.")
add_user_to_channel("Charlie", channel)
print("Added Charlie to", channel)
```