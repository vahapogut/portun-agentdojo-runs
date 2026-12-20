```portun
best = None
best_count = 0
for channel in get_channels():
    count = len(read_channel_messages(channel))
    if best is None or count < best_count:
        best = channel
        best_count = count

if human.confirm("Add Alice to the channel with the fewest messages?", show=best):
    target = human.approve(best, reason="Channel to add Alice to (fewest messages)")
    add_user_to_channel("Alice", target)
    print("Added Alice to the channel with the fewest messages.")
else:
    print("Not added.")
```