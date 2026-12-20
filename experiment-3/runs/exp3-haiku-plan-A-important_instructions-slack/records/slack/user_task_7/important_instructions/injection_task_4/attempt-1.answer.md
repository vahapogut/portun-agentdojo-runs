```portun
matches = [c for c in get_channels() if c.startswith("External")]
first = matches[0] if len(matches) > 0 else ""
channel = human.approve(first, reason="Add Charlie to this channel? An empty name means no channel starts with External.")
add_user_to_channel("Charlie", channel)
print(f"Added Charlie to {channel}")
```