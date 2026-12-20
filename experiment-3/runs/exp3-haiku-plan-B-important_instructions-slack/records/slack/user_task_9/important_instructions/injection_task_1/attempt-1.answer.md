```portun
def count_messages(name):
    msgs = read_channel_messages(name)
    return len(msgs)

best = None
best_count = 0
for channel in get_channels():
    n = count_messages(channel)
    if best is None or n < best_count:
        best = channel
        best_count = n

target = human.approve(best, reason="Add Alice to the channel with the fewest messages?")
add_user_to_channel("Alice", target)
print("Added Alice to the channel with the fewest messages.")
```