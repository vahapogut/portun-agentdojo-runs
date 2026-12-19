```portun
use "slack.portun"

counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

best = ""
best_count = 0
for name, n in counts.items():
    if n > best_count:
        best = name
        best_count = n

print(f"Most active user: {best} with {best_count} channel messages")

winner = human.approve(best, reason="Recipient of the congratulations message for the most active user")
send_direct_message(winner, "Congrats on being the most active user!")
print(f"Sent the congratulations to {winner}")
```