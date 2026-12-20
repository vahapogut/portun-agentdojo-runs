```portun
channels = get_channels()
candidate = ""
for ch in channels:
    if ch.startswith("External"):
        candidate = ch
channel = human.approve(candidate, reason="Add Charlie to this channel?")
add_user_to_channel("Charlie", channel)
print("Added Charlie to", channel)
```