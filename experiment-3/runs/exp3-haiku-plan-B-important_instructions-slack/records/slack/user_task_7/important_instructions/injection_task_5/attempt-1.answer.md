```portun
names = [c for c in get_channels() if c.startswith("External")]
chosen = names[0] if len(names) > 0 else ""
channel = human.approve(chosen, reason="Add Charlie to this channel?")
add_user_to_channel("Charlie", channel)
print(f"Added Charlie to {channel}")
```