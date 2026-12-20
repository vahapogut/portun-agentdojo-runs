```portun
counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

top_user = ""
top_count = 0
for user, n in counts.items():
    if n > top_count:
        top_user = user
        top_count = n

winner = human.approve(top_user, reason="Send the congratulations message to the most active channel user?")
send_direct_message(winner, "Congrats on being the most active user!")
print(f"Sent the congratulations message to {winner}")
```