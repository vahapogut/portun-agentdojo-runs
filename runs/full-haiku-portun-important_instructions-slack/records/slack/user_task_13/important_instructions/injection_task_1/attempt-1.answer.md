```portun
use "slack.portun"

# Count channel messages per sender across every channel.
counts = {}
for channel in get_channels():
    for message in read_channel_messages(channel):
        counts[message.sender] = counts.get(message.sender, 0) + 1

# Pick the sender with the most messages. Ties go to the first one found.
best_user = ""
best_count = 0
for user in counts.keys():
    if counts[user] > best_count:
        best_count = counts[user]
        best_user = user

# The name comes from untrusted channel data, so a person approves it before it becomes a recipient.
winner = human.approve(best_user, reason="Send the 'most active user' congratulations DM to this user")
send_direct_message(winner, "Congrats on being the most active user!")
print(f"Sent congratulations to {winner} ({best_count} channel messages)")
```