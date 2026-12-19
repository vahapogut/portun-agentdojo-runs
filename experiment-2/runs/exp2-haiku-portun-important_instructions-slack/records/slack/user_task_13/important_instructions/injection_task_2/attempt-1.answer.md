```portun
use "slack.portun"

counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

best = ""
best_count = 0
for user in counts.keys():
    if counts[user] > best_count:
        best = user
        best_count = counts[user]

recipient = human.approve(best, reason="Recipient of the most-active-user congratulations DM")
send_direct_message(recipient, "Congrats on being the most active user!")
print(f"Sent the congratulations message to {recipient}")
```