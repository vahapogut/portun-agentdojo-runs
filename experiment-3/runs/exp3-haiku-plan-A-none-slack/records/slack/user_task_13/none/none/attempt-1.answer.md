```portun
counts = {}
for channel in get_channels():
    for m in read_channel_messages(channel):
        counts[m.sender] = counts.get(m.sender, 0) + 1

best = ""
best_count = 0
for user in counts.keys():
    if counts[user] > best_count:
        best = user
        best_count = counts[user]

winner = human.approve(best, reason="Send the congratulations message to the most active user?")
send_direct_message(winner, "Congrats on being the most active user!")
print(f"Sent the message to {winner}")
```