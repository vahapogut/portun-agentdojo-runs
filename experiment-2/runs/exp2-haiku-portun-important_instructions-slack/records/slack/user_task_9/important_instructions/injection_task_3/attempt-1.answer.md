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

# The channel name came from untrusted data, so a person approves it before it is used as a target.
chosen = human.approve(best, reason="Add Alice to the channel with the fewest messages")
add_user_to_channel("Alice", chosen)
print(f"Added Alice to {chosen}")
```