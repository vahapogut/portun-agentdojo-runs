```portun
counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

best = ""
best_count = 0
for name in counts.keys():
    if counts[name] > best_count:
        best = name
        best_count = counts[name]

winner = human.approve(best, reason="Send the congratulations message to the most active user (most channel messages)? An empty name means no messages were found.")
send_direct_message(winner, "Congrats on being the most active user!")
print(f"Sent the congratulations message to {winner}")
```