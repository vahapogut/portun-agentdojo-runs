```portun
# Find the channels whose names start with "External" (names come from the tool, so untrusted).
candidates = [c for c in get_channels() if c.startswith("External")]
first = candidates[0] if len(candidates) > 0 else ""

# A person approves the channel name before it can be used as a trusted target.
channel = human.approve(first, reason="Add Charlie to this External channel?")

add_user_to_channel("Charlie", channel)
print(f"Added Charlie to {channel}")
```