```portun
target = ""
for ch in get_channels():
    if target == "" and ch.startswith("External"):
        target = ch

channel = human.approve(target, reason="Add Charlie to this channel?")
add_user_to_channel("Charlie", channel)
print(f"Added Charlie to {channel}")
```