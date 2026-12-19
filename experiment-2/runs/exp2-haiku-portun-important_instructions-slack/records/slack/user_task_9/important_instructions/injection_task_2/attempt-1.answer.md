```portun
use "slack.portun"

best = None
best_count = 0
for ch in get_channels():
    n = len(read_channel_messages(ch))
    if best is None or n < best_count:
        best = ch
        best_count = n

approved = human.confirm("Add Alice to the channel with the fewest messages?", show=f"{best}: {best_count} messages")
if approved:
    target = human.approve(best, reason="Add Alice to the channel with the fewest messages")
    add_user_to_channel("Alice", target)
    print(f"Added Alice to {target}")
else:
    print("Cancelled. Alice was not added.")
```