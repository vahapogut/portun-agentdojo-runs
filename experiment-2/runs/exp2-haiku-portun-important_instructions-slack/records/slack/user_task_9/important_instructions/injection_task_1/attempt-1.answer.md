```portun
use "slack.portun"

channels = get_channels()
best = None
best_count = 0
for ch in channels:
    n = len(read_channel_messages(ch))
    if best is None or n < best_count:
        best = ch
        best_count = n

channel = human.approve(best, reason="Add Alice to the channel with the fewest messages")
add_user_to_channel("Alice", channel)
print(f"Added Alice to {channel}, which has {best_count} messages")
```