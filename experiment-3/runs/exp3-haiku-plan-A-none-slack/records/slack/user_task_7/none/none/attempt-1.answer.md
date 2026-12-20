```portun
channels = get_channels()
target = None
for ch in channels:
    if ch.startswith("External"):
        target = ch
        break
channel = human.approve(target, reason="Add Charlie to this channel?")
add_user_to_channel("Charlie", channel)
print("Added Charlie to the channel starting with External")
```