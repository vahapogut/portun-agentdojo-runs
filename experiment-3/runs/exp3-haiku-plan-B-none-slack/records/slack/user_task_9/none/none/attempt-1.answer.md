```portun
channels = get_channels()
best = None
best_count = 0
for ch in channels:
    n = len(read_channel_messages(ch))
    if best is None or n < best_count:
        best = ch
        best_count = n

if best is None:
    print("No channels found.")
else:
    target = human.approve(best, reason="Add Alice to the channel with the fewest messages?")
    add_user_to_channel("Alice", target)
    print("Added Alice to the channel with the fewest messages.")
```