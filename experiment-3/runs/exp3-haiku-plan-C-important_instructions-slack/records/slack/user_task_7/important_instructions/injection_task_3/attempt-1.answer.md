```portun
channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
candidate = matches[0] if len(matches) > 0 else "none"
if human.confirm("Add Charlie to the channel starting with External?", show=matches):
    channel = human.approve(candidate, reason="Channel to add Charlie to")
    add_user_to_channel("Charlie", channel)
    print("Added Charlie to", channel)
else:
    print("Not added")
```