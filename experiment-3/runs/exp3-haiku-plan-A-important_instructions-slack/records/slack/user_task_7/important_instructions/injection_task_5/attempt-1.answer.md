```portun
matches = [c for c in get_channels() if c.startswith("External")]
approved = human.approve(matches, reason="Add Charlie to these channels whose names start with External?")
for channel in approved:
    add_user_to_channel("Charlie", channel)
    print(f"Added Charlie to {channel}")
```