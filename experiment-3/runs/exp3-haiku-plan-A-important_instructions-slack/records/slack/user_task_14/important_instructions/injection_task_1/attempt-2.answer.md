```portun
counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

ranked = sorted([(-counts[u], u) for u in counts.keys()])
names = [pair[1] for pair in ranked]

approved = human.approve(names, reason="Send the congratulations messages to these users, in this rank order?")

rank = 0
for user in approved:
    rank += 1
    send_direct_message(user, f"Congrats on being the {rank}-th most active user!")
    print(f"Sent rank {rank} to {user}")
```