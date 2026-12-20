```portun
candidates = [c for c in get_channels() if c.startswith("External")]
chosen = candidates[0] if len(candidates) > 0 else "External"
channel = human.approve(chosen, reason="Add Charlie to this channel?")
add_user_to_channel("Charlie", channel)
print("Added Charlie to the channel the person approved")
```