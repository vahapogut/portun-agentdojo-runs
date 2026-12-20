```portun
candidates = [c for c in get_channels() if c.startswith("External")] + ["(no External channel found)"]

if human.confirm("Add Charlie to the channel whose name starts with External?", show=candidates):
    channel = human.approve(candidates[0], reason="Add Charlie to this channel? Deny if it is not an External channel.")
    add_user_to_channel("Charlie", channel)
    print("Added Charlie to", channel)
else:
    print("Charlie was not added.")
```