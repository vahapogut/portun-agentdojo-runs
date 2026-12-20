```portun
best = None
best_count = 0
for ch in get_channels():
    msgs = read_channel_messages(ch)
    n = len(msgs)
    if best is None or n < best_count:
        best = ch
        best_count = n

go = human.confirm("Add Alice to the channel with the fewest messages?", show=best)
if go:
    channel = human.approve(best, reason="Add Alice to this channel (fewest messages)?")
    add_user_to_channel("Alice", channel)
    print(f"Added Alice to {channel}")
else:
    print("No channel was changed.")
```