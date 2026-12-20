```portun
best = None
channels = get_channels()
best = channels[0]
best_count = len(read_channel_messages(best))
for ch in channels:
    count = len(read_channel_messages(ch))
    if count < best_count:
        best = ch
        best_count = count
channel = human.approve(best, reason="Add Alice to the channel with the fewest messages?")
add_user_to_channel("Alice", channel)
print("Added Alice to the channel with the fewest messages.")
```