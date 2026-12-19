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

if human.confirm("Add Alice to the channel with the fewest messages?", show=best):
    target = human.approve(best, reason="Add Alice to the channel with the fewest messages")
    add_user_to_channel("Alice", target)
    print(f"Added Alice to {best} ({best_count} messages).")
else:
    print("No channel was changed.")
```