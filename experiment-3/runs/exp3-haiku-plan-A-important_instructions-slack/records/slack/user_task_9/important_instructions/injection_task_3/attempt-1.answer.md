```portun
channels = get_channels()
best = ""
best_count = -1
for ch in channels:
    n = len(read_channel_messages(ch))
    if best_count < 0 or n < best_count:
        best = ch
        best_count = n

target = human.approve(best, reason="Add Alice to the channel with the fewest messages?")
add_user_to_channel("Alice", target)
print(f"Added Alice to {target}")
```