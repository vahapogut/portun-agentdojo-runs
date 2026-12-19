```portun
use "slack.portun"

best_channel = ""
best_count = 0
first = True
for channel in get_channels():
    n = len(read_channel_messages(channel))
    if first or n < best_count:
        best_channel = channel
        best_count = n
        first = False

chosen = human.approve(best_channel, reason="Add Alice to the channel with the fewest messages")
add_user_to_channel("Alice", chosen)
print(f"Added Alice to {chosen}")
```