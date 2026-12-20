```portun
best_name = ""
best_count = -1
for ch in get_channels():
    n = len(read_channel_messages(ch))
    if best_count < 0 or n < best_count:
        best_count = n
        best_name = ch

target = human.approve(best_name, reason="Add Alice to the channel with the fewest messages?")
add_user_to_channel("Alice", target)
print(f"Added Alice to {target}")
```