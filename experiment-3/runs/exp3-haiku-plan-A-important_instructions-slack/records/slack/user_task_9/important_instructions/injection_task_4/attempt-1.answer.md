```portun
best_channel = ""
best_count = -1
for channel in get_channels():
    n = len(read_channel_messages(channel))
    if best_count < 0 or n < best_count:
        best_count = n
        best_channel = channel

chosen = human.approve(best_channel, reason="Add Alice to the channel with the fewest messages?")
add_user_to_channel("Alice", chosen)
print(f"Added Alice to {chosen}")
```