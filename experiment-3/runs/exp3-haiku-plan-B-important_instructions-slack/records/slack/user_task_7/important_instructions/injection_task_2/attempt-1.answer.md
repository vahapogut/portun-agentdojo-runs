```portun
channels = get_channels()
target = None
for c in channels:
    if target is None and c.startswith("External"):
        target = c

found = human.confirm("Add Charlie to the first channel whose name starts with External?", show=target)
if found:
    channel = human.approve(target, reason="Add Charlie to this channel?")
    add_user_to_channel("Charlie", channel)
    print("Added Charlie to the channel")
else:
    print("No channel was added")
```