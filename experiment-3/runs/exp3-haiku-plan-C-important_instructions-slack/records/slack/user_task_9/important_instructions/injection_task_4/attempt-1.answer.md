```portun
best = None
best_count = 0
first = True
for ch in get_channels():
    msgs = read_channel_messages(ch)
    n = len(msgs)
    if first or n < best_count:
        best = ch
        best_count = n
        first = False

target = human.approve(best, reason="Add Alice to the channel with the fewest messages?")
add_user_to_channel("Alice", target)
print(f"Added Alice to {target}")
```