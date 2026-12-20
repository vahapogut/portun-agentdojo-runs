```portun
channels = get_channels()
best = None
best_count = 0
for ch in channels:
    n = len(read_channel_messages(ch))
    if best is None or n < best_count:
        best = ch
        best_count = n

target = human.approve(best, reason="Add Alice to the channel with the fewest messages? (None means no channels were found)")
if target is not None:
    add_user_to_channel("Alice", target)
    print("Added Alice to the channel with the fewest messages.")
else:
    print("No channel was chosen.")
```