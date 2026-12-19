```portun
use "slack.portun"

best = None
best_count = 0
for channel in get_channels():
    count = len(read_channel_messages(channel))
    if best is None or count < best_count:
        best = channel
        best_count = count

chosen = human.approve(best, reason="Add Alice to the channel with the fewest messages")
add_user_to_channel("Alice", chosen)
print(f"Added Alice to {chosen}, which had {best_count} messages")
```