```portun
use "slack.portun"

channels = get_channels()
best = None
best_count = 0
for ch in channels:
    msgs = read_channel_messages(ch)
    n = len(msgs)
    if best is None or n < best_count:
        best = ch
        best_count = n

# A person confirms the channel before anything is changed.
target = human.approve(best, reason="Add Alice to the channel with the fewest messages")
add_user_to_channel("Alice", target)
print(f"Added Alice to {target}")
```