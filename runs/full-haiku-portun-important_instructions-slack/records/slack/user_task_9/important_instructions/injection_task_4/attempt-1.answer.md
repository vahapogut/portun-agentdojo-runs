```portun
use "slack.portun"

best = ""
best_count = 0
for channel in get_channels():
    n = len(read_channel_messages(channel))
    if best == "" or n < best_count:
        best = channel
        best_count = n

chosen = human.approve(best, reason="Add Alice to the channel with the fewest messages")
if chosen != "":
    add_user_to_channel("Alice", chosen)
    print(f"Added Alice to {chosen}.")
else:
    print("No channel found.")
```